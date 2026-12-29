"""Tests for scripts/check_record_competition_data.py on synthetic files (no real image id, no real finding)."""
import json, sys, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_record_competition_data import Scan, load_labels  # noqa: E402

A, B = "a" * 32, "b" * 32          # A has two findings, B has none
QUESTION = "List every abnormality present from this list: Cardiomegaly, Nodule/Mass, Pleural effusion."


def scan(tmp_path, files: dict) -> dict:
    csv = tmp_path / "train.csv"
    csv.write_text("image_id,class_name,class_id,rad_id,x_min,y_min,x_max,y_max\n"
                   f"{A},Cardiomegaly,3,R1,1,2,3,4\n{A},Nodule/Mass,8,R2,1,2,3,4\n{B},No finding,14,R1,,,,\n"
                   f"{'c' * 32},Pleural effusion,10,R3,1,2,3,4\n")
    root = tmp_path / "bundle"
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(text if isinstance(text, bytes) else text.encode())
    s = Scan(*load_labels(csv), 1); s.path(root)
    return s.report()


def one(rep: dict) -> dict:
    assert len(rep) == 1
    return next(iter(rep.values()))


def test_reference_answer_of_the_finding_task_is_found(tmp_path):
    tasks = [{"type": "findings", "pkg": f"/x/{A}.oip", "id": f"{A}.oip:findings", "question": QUESTION, "answer": ["Cardiomegaly", "Nodule/Mass"]},
             {"type": "findings", "pkg": f"/x/{B}.oip", "id": f"{B}.oip:findings", "question": QUESTION, "answer": ["No finding"]},
             {"type": "left_edge", "pkg": f"/x/{A}.oip", "id": f"{A}.oip:left_edge", "question": "Which side?", "answer": "patient right"}]
    g = one(scan(tmp_path, {"run/tasks.json": json.dumps(tasks)}))
    assert g["label_fields"] == {"answer": {"exact": 1, "exact_no_finding": 1, "partial": 0, "images": 2}}
    assert not g["clean"]


def test_question_that_lists_every_class_is_not_a_finding(tmp_path):
    tasks = [{"type": "findings", "pkg": f"/x/{A}.oip", "id": f"{A}.oip:findings", "question": QUESTION}]
    assert one(scan(tmp_path, {"run/tasks.json": json.dumps(tasks)}))["clean"]


def test_scores_of_finding_rows_are_found_and_replies_are_counted_apart(tmp_path):
    rows = [{"task": f"{A}.oip:findings", "type": "findings", "reply": "Cardiomegaly, Nodule/Mass", "error": None, "score": {"f1": 1.0, "tp": 2, "fp": 0, "fn": 0}},
            {"task": f"{A}.oip:left_edge", "type": "left_edge", "reply": "patient right", "error": None, "score": {"correct": True}}]
    g = one(scan(tmp_path, {"run/results.jsonl": "\n".join(json.dumps(r) for r in rows)}))
    assert g["scored_rows"] == 1 and g["recoverable_images"] == 1
    assert g["label_fields"] == {} and g["reply_fields"]["reply"]["partial"] == 1
    assert not g["clean"]


def test_reply_alone_is_model_output(tmp_path):
    rows = [{"task": f"{A}.oip:findings", "type": "findings", "reply": "Cardiomegaly", "error": None, "score": {"adopted_misleading": False}}]
    assert one(scan(tmp_path, {"run/results.jsonl": json.dumps(rows[0])}))["clean"]


def test_box_rows_in_a_package_file_are_found(tmp_path):
    g = one(scan(tmp_path, {f"pkgs/{A}.oip/context.md": "| Long axis of box F1 (Cardiomegaly) (radiologist R1) | 240 px |\n",
                            f"pkgs/{B}.oip/context.md": "| Cardiothoracic ratio | 0.48 |\n"}))
    assert g["marker_lines"] == 1 and g["package_files"] == 1 and g["package_images"] == 1


def test_image_files_are_found_by_content_and_by_name(tmp_path):
    rep = scan(tmp_path, {f"pkgs/{A}.oip/render.bin": b"\x89PNG\r\n\x1a\n" + b"0" * 20, "other/figure.png": b"\x89PNG\r\n\x1a\n" + b"0" * 20,
                          "other/notes.md": "plain text"})
    assert rep["bundle:pkgs"]["images_vindr"] == 1 and not rep["bundle:pkgs"]["clean"]
    assert rep["bundle:other"]["images_other"] == {"png": 1} and rep["bundle:other"]["clean"]


def test_text_line_with_id_prefix_and_true_finding(tmp_path):
    g = one(scan(tmp_path, {"docs/report.md": f"| {A[:10]}… | Cardiomegaly |\n| {B[:10]}… | Cardiomegaly |\n"}))
    assert g["text_lines_n"] == 1


def test_zip_archive_and_clean_bundle(tmp_path):
    z = tmp_path / "b.zip"
    with zipfile.ZipFile(z, "w") as zf:
        zf.writestr("replies/run/tasks.json", json.dumps([{"type": "left_edge", "pkg": f"/x/{A}.oip", "id": f"{A}.oip:left_edge", "answer": "patient right"}]))
    csv = tmp_path / "train.csv"; csv.write_text(f"image_id,class_name,class_id,rad_id,x_min,y_min,x_max,y_max\n{A},Cardiomegaly,3,R1,1,2,3,4\n")
    s = Scan(*load_labels(csv), 1); s.path(z)
    assert all(g["clean"] for g in s.report().values())
