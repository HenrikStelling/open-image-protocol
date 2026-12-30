"""scripts/check_record_competition_data.py reads a PDF as its text: a line with an image id and a true finding is found,
embedded images are counted, and without poppler the PDF is counted as not read."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_record_competition_data as crc  # noqa: E402

IID = "0123456789abcdef0123456789abcdef"
LABELS = {IID: frozenset({"Cardiomegaly"}), "f" * 32: frozenset()}
CLASSES = ["Cardiomegaly", "Pleural effusion"]


def scan(monkeypatch, text, images=0):
    monkeypatch.setattr(crc, "pdf_text", lambda data: (text, images))
    s = crc.Scan(LABELS, CLASSES, 1)
    s.file("record", "tables.pdf", b"%PDF-1.7\n\xff\xfe binary")
    return s.report()["record:."]


def test_pdf_text_with_a_finding_of_an_image_is_found(monkeypatch):
    g = scan(monkeypatch, f"Table 1\n{IID[:12]}  Cardiomegaly  correct\n")
    assert g["pdf_files_read_as_text"] == 1 and g["text_lines_n"] == 1 and not g["clean"]


def test_pdf_text_without_image_statements_is_clean(monkeypatch):
    g = scan(monkeypatch, "Accuracy per model\nCardiomegaly was named in 12 of 100 replies\n", images=3)
    assert g["clean"] and g["images_other"] == {"embedded in a pdf": 3}


def test_pdf_is_counted_as_not_read_without_poppler(monkeypatch):
    g = scan(monkeypatch, None)
    assert g["images_other"] == {"pdf, not read": 1} and g["pdf_files_read_as_text"] == 0
