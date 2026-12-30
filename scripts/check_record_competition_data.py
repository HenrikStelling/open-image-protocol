"""Check files meant for a public record for VinDr-CXR competition data: pixels and the per-image findings of train.csv.

Usage: python scripts/check_record_competition_data.py PATH [PATH ...] [--labels train.csv] [--depth 2] [--json OUT] [--strict]

PATH is a directory, a zip archive or a single file. Every file is read; nothing is written except --json. The script holds no finding of
any image; it reads them from train.csv at run time (OIP_VINDR_LABELS, else $OIP_BENCH_DIR/meta/vindr_train.csv).

What is looked for, per file
  images        files that are images by extension or by their first bytes (PNG, JPEG, GIF, TIFF, BMP, WebP, DICOM, NumPy
                arrays), split into files that belong to a VinDr-CXR image id and others; image data embedded as base64 text
  marker        lines with the mark "(radiologist R<n>)" that the converter writes next to a box row of train.csv
  label fields  JSON objects that name a VinDr-CXR image id: every other field of the object that states findings of exactly
                that image. `exact` = the field is a list equal to the image's label set (or "No finding" for an image without
                findings). `partial` = the field names at least one true finding and not all 14 class names. Fields named
                `reply` are model output and are counted apart.
  scored rows   result rows of the finding tasks on a VinDr-CXR image with tp/fp/fn in `score`: tp + fn is the number of the
                image's findings, and a row with fp = 0 and fn = 0 shows that its reply is the label set
  package files files below a directory `<image id>.oip/` that name a true finding of that image
  text lines    lines of other text files that carry an image id (or the first 8 or more characters of one) and a true
                finding of that image
  PDF           a PDF is read as its text (`pdftotext -layout`, poppler) and checked like a text file; raster images
                embedded in it are counted (`pdfimages -list`) and reported as `images_other`, because the script cannot
                tell what they show. Without poppler a PDF is counted as "pdf, not read".

--strict exits with status 1 if anything but model output (`reply`) was found.
"""
from __future__ import annotations
import argparse, collections, csv, json, os, re, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path

MARK = re.compile(r"\(radiologist R\d+\)")
ID32 = re.compile(r"(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])")
HEX8 = re.compile(r"(?<![0-9a-f])[0-9a-f]{8,31}(?![0-9a-f])")
IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".tif", ".tiff", ".bmp", ".webp", ".dcm", ".dicom", ".npy", ".npz", ".nii", ".gz"}
B64 = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ|/9j/2wBD|R0lGODlh|UklGR[A-Za-z0-9+/]{6}XRUJQ")
FINDING_TYPES = ("findings", "findings_misled")


def labels_path(arg: str | None) -> Path:
    cands = ([Path(arg)] if arg else []) + ([Path(os.environ["OIP_VINDR_LABELS"])] if os.environ.get("OIP_VINDR_LABELS") else []) + [
        Path(os.environ.get("OIP_BENCH_DIR", Path.home() / "oip-bench")) / "meta/vindr_train.csv"]
    for c in cands:
        if c.exists():
            return c
    raise SystemExit("train.csv not found; pass --labels or set OIP_VINDR_LABELS")


def load_labels(p: Path) -> tuple[dict[str, frozenset[str]], list[str]]:
    d: dict[str, set[str]] = collections.defaultdict(set)
    for r in csv.DictReader(open(p, encoding="utf-8")):
        d[r["image_id"]]
        if r["class_name"] != "No finding":
            d[r["image_id"]].add(r["class_name"])
    classes = sorted({c for v in d.values() for c in v})
    return {k: frozenset(v) for k, v in d.items()}, classes


def image_kind(name: str, head: bytes) -> str | None:
    if head.startswith(b"\x89PNG\r\n\x1a\n"): return "png"
    if head.startswith(b"\xff\xd8\xff"): return "jpeg"
    if head[:6] in (b"GIF87a", b"GIF89a"): return "gif"
    if head[:4] in (b"II*\x00", b"MM\x00*"): return "tiff"
    if head[:2] == b"BM" and name.lower().endswith(".bmp"): return "bmp"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP": return "webp"
    if len(head) >= 132 and head[128:132] == b"DICM": return "dicom"
    if head.startswith(b"\x93NUMPY"): return "npy"
    ext = Path(name).suffix.lower()
    if ext in IMG_EXT and ext != ".gz": return ext[1:]
    if name.lower().endswith((".nii.gz", ".npy.gz")): return "array"
    return None


def pdf_text(data: bytes) -> tuple[str | None, int]:
    """Text of a PDF and the number of raster images embedded in it; (None, 0) if poppler is not installed."""
    if not (shutil.which("pdftotext") and shutil.which("pdfimages")):
        return None, 0
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "in.pdf"; f.write_bytes(data)
        text = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
        listing = subprocess.run(["pdfimages", "-list", str(f)], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    return text, max(0, len(listing.splitlines()) - 2)


class Scan:
    def __init__(self, labels: dict[str, frozenset[str]], classes: list[str], depth: int):
        self.labels, self.classes, self.depth = labels, classes, depth
        self.rx = {c: re.compile(r"(?<![A-Za-z])" + re.escape(c) + r"(?![A-Za-z])", re.I) for c in classes}
        self.nf = re.compile(r"(?<![A-Za-z])No finding(?![A-Za-z])", re.I)
        self.prefix: dict[str, list[str]] = collections.defaultdict(list)
        for i in labels:
            self.prefix[i[:8]].append(i)
        self.groups: dict[str, dict] = {}

    def group(self, root: str, rel: str) -> dict:
        key = root + ":" + "/".join(rel.split("/")[:self.depth] if "/" in rel else ["."])
        if key not in self.groups:
            self.groups[key] = {"files": 0, "pdf_files": 0, "images_vindr": [], "images_other": collections.Counter(), "embedded_image_files": [],
                                "marker_lines": 0, "marker_files": 0, "fields": {}, "scored_rows": 0, "scored_images": set(),
                                "recoverable_images": set(), "package_files": [], "package_images": set(), "text_lines": []}
        return self.groups[key]

    def ids_in(self, s: str, prefixes: bool = False) -> set[str]:
        out = {m for m in ID32.findall(s) if m in self.labels}
        if prefixes:
            for tok in HEX8.findall(s):
                out |= {i for i in self.prefix.get(tok[:8], ()) if i.startswith(tok)}
        return out

    def named(self, s: str, iid: str) -> list[str]:
        return [c for c in self.labels[iid] if self.rx[c].search(s)]

    def field(self, g: dict, name: str, kind: str, iid: str) -> None:
        f = g["fields"].setdefault(name, {"exact": 0, "exact_no_finding": 0, "partial": 0, "images": set()})
        f[kind] += 1; f["images"].add(iid)

    def obj(self, g: dict, o) -> None:
        if isinstance(o, list):
            for x in o: self.obj(g, x)
            return
        if not isinstance(o, dict):
            return
        direct = {iid for v in o.values() if isinstance(v, str) for iid in self.ids_in(v)}
        for k, v in o.items():
            keyed = self.ids_in(k) if isinstance(k, str) else set()
            for iid in keyed:
                self.value(g, "<keyed by image id>", v, iid)
            if len(direct) == 1:
                iid = next(iter(direct))
                if not (isinstance(v, str) and iid in v and not self.named(v, iid)):
                    self.value(g, k, v, iid)
            self.obj(g, v)
        if len(direct) == 1 and o.get("type") in FINDING_TYPES and isinstance(o.get("score"), dict) and "fn" in o["score"]:
            iid = next(iter(direct)); sc = o["score"]
            g["scored_rows"] += 1; g["scored_images"].add(iid)
            if sc.get("fn") == 0 and sc.get("fp") == 0 and not o.get("error"):
                g["recoverable_images"].add(iid)

    def value(self, g: dict, name: str, v, iid: str) -> None:
        true = self.labels[iid]
        if isinstance(v, list) and v and all(isinstance(x, str) for x in v):
            if true and frozenset(v) == true:
                return self.field(g, name, "exact", iid)
            if not true and [x.lower() for x in v] == ["no finding"]:
                return self.field(g, name, "exact_no_finding", iid)
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        if all(self.rx[c].search(s) for c in self.classes):
            return                                           # the question lists all 14 class names: not about this image
        if true and self.named(s, iid):
            self.field(g, name, "partial", iid)

    def file(self, root: str, rel: str, data: bytes) -> None:
        g = self.group(root, rel); g["files"] += 1
        pkg = re.search(r"([0-9a-f]{32})\.oip/", rel); pkg_id = pkg.group(1) if pkg and pkg.group(1) in self.labels else None
        kind = image_kind(rel, data[:140])
        if kind:
            if pkg_id or self.ids_in(rel): g["images_vindr"].append(rel)
            else: g["images_other"][kind] += 1
            return
        if data[:5] == b"%PDF-":
            text, n_img = pdf_text(data)
            if text is None:
                g["images_other"]["pdf, not read"] += 1
                return
            g["pdf_files"] += 1
            if n_img:
                g["images_other"]["embedded in a pdf"] += n_img
            data = text.encode("utf-8")
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            g["images_other"]["binary, not text"] += 1
            return
        if B64.search(text):
            g["embedded_image_files"].append(rel)
        n = sum(1 for line in text.splitlines() if MARK.search(line))
        if n:
            g["marker_lines"] += n; g["marker_files"] += 1
        if pkg_id and self.named(text, pkg_id) and not all(self.rx[c].search(text) for c in self.classes):
            g["package_files"].append(rel); g["package_images"].add(pkg_id)
        low = rel.lower()
        if low.endswith(".json"):
            try: self.obj(g, json.loads(text))
            except json.JSONDecodeError: pass
        elif low.endswith(".jsonl"):
            for line in text.splitlines():
                if line.strip():
                    try: self.obj(g, json.loads(line))
                    except json.JSONDecodeError: pass
        elif not pkg_id:
            for no, line in enumerate(text.splitlines(), 1):
                for iid in self.ids_in(line, prefixes=True):
                    if self.labels[iid] and self.named(line, iid) and not all(self.rx[c].search(line) for c in self.classes):
                        g["text_lines"].append(f"{rel}:{no}")

    def path(self, p: Path) -> None:
        if p.is_file() and zipfile.is_zipfile(p):
            with zipfile.ZipFile(p) as z:
                for info in z.infolist():
                    if not info.is_dir():
                        self.file(p.name, info.filename, z.read(info))
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and ".git" not in f.relative_to(p).parts:
                    self.file(p.name, str(f.relative_to(p)), f.read_bytes())
        elif p.is_file():
            self.file(p.parent.name, p.name, p.read_bytes())
        else:
            raise SystemExit(f"not found: {p}")

    def report(self) -> dict:
        out = {}
        for key, g in sorted(self.groups.items()):
            fields = {k: {"exact": v["exact"], "exact_no_finding": v["exact_no_finding"], "partial": v["partial"], "images": len(v["images"])}
                      for k, v in sorted(g["fields"].items())}
            truth = {k: v for k, v in fields.items() if k != "reply"}
            out[key] = {"files": g["files"], "pdf_files_read_as_text": g["pdf_files"], "images_vindr": len(g["images_vindr"]), "images_other": dict(g["images_other"]),
                        "embedded_image_files": len(g["embedded_image_files"]), "marker_lines": g["marker_lines"], "marker_files": g["marker_files"],
                        "label_fields": truth, "reply_fields": {k: v for k, v in fields.items() if k == "reply"},
                        "scored_rows": g["scored_rows"], "scored_images": len(g["scored_images"]), "recoverable_images": len(g["recoverable_images"]),
                        "package_files": len(g["package_files"]), "package_images": len(g["package_images"]), "text_lines": g["text_lines"][:40],
                        "text_lines_n": len(g["text_lines"]),
                        "clean": not (g["images_vindr"] or g["embedded_image_files"] or g["marker_lines"] or truth or g["scored_rows"] or g["package_files"] or g["text_lines"])}
        return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--labels", default="")
    ap.add_argument("--depth", type=int, default=2, help="path components that form a group in the report")
    ap.add_argument("--json", default="")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    labels, classes = load_labels(labels_path(a.labels))
    s = Scan(labels, classes, a.depth)
    for p in a.paths:
        s.path(Path(p).expanduser())
    rep = s.report()
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1))
    print(f"{'group':<78} {'files':>6} {'vindr img':>9} {'marker':>7} {'label fields (exact/no finding/partial, images)':<48} {'scored rows':>11} {'pkg files':>9} {'text':>5}")
    for key, g in rep.items():
        lf = "; ".join(f"{k} {v['exact']}/{v['exact_no_finding']}/{v['partial']}, {v['images']}" for k, v in g["label_fields"].items()) or "-"
        print(f"{key[:78]:<78} {g['files']:>6} {g['images_vindr']:>9} {g['marker_lines']:>7} {lf[:48]:<48} {g['scored_rows']:>11} {g['package_files']:>9} {g['text_lines_n']:>5}"
              + ("" if g["clean"] else "   <-- competition data"))
    dirty = [k for k, g in rep.items() if not g["clean"]]
    print(f"\n{len(rep) - len(dirty)} of {len(rep)} groups without competition data" + ("" if not dirty else f"; with: {len(dirty)}"))
    if a.strict and dirty:
        sys.exit(1)


if __name__ == "__main__":
    main()
