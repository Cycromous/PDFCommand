import os
import sys
import threading
import time
import zipfile

import fitz
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "PDFCommand")))

from PDFEditor import EditorFrame
from PDFSplitter import parse_page_range
from security_helpers import (
    MAX_RENDER_PIXELS,
    atomic_write_bytes,
    compute_safe_render_scale,
    resolve_non_clobber_path,
    validate_docx_archive,
    validate_local_file_path,
)


def test_validate_local_file_path_rejects_unc_and_invalid(tmp_path):
    with pytest.raises(ValueError, match="UNC"):
        validate_local_file_path(r"\\attacker\share\evil.pdf", allowed_extensions={".pdf"})

    with pytest.raises(FileNotFoundError):
        validate_local_file_path(str(tmp_path / "missing.pdf"), allowed_extensions={".pdf"})

    txt_file = tmp_path / "notes.txt"
    txt_file.write_text("hello", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported file type"):
        validate_local_file_path(str(txt_file), allowed_extensions={".pdf"})

    pdf_file = tmp_path / "big.pdf"
    pdf_file.write_bytes(b"%PDF-1.4" + b"0" * 1024)
    with pytest.raises(ValueError, match="maximum allowed size"):
        validate_local_file_path(str(pdf_file), allowed_extensions={".pdf"}, max_bytes=100)

    ok_path = validate_local_file_path(str(pdf_file), allowed_extensions={".pdf"}, max_bytes=4096)
    assert os.path.isfile(ok_path)


def test_compute_safe_render_scale_guards_zero_and_extreme_aspect():
    with pytest.raises(ValueError):
        compute_safe_render_scale(100, 0, 800)

    with pytest.raises(ValueError):
        compute_safe_render_scale(0, 100, 800)

    # Extreme aspect ratio: tiny height, huge width must stay within pixel cap
    scale = compute_safe_render_scale(50000, 0.1, 1000)
    assert (50000 * scale) * (0.1 * scale) <= MAX_RENDER_PIXELS + 1


def test_atomic_write_bytes_preserves_original_on_unc_and_writes_cleanly(tmp_path):
    target = tmp_path / "doc.pdf"
    target.write_bytes(b"original-data")

    atomic_write_bytes(str(target), b"updated-data")
    assert target.read_bytes() == b"updated-data"

    with pytest.raises(ValueError, match="UNC"):
        atomic_write_bytes(r"\\server\share\doc.pdf", b"data")


def test_resolve_non_clobber_path_avoids_overwrites_and_batch_collisions(tmp_path):
    existing = tmp_path / "report.pdf"
    existing.write_bytes(b"existing")

    first = resolve_non_clobber_path(str(tmp_path), "report", ext=".pdf")
    assert os.path.basename(first) == "report (1).pdf"

    second = resolve_non_clobber_path(str(tmp_path), "report", ext=".pdf", reserved={first})
    assert os.path.basename(second) == "report (2).pdf"


def test_validate_docx_archive_blocks_fake_macro_and_external_template(tmp_path):
    fake_docx = tmp_path / "fake.docx"
    fake_docx.write_bytes(b"not a zip file")
    with pytest.raises(ValueError, match="valid .docx"):
        validate_docx_archive(str(fake_docx))

    macro_docx = tmp_path / "macro.docx"
    with zipfile.ZipFile(macro_docx, "w") as zf:
        zf.writestr("[Content_Types].xml", "<Types/>")
        zf.writestr("word/vbaProject.bin", b"macro-payload")
    with pytest.raises(ValueError, match="Macro-enabled"):
        validate_docx_archive(str(macro_docx))

    ext_docx = tmp_path / "ext_template.docx"
    rels_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/attachedTemplate" '
        'Target="file://attacker/share/evil.dotm" TargetMode="External"/>'
        "</Relationships>"
    )
    with zipfile.ZipFile(ext_docx, "w") as zf:
        zf.writestr("[Content_Types].xml", "<Types/>")
        zf.writestr("word/_rels/settings.xml.rels", rels_xml)
    with pytest.raises(ValueError, match="external template"):
        validate_docx_archive(str(ext_docx))

    clean_docx = tmp_path / "clean.docx"
    with zipfile.ZipFile(clean_docx, "w") as zf:
        zf.writestr("[Content_Types].xml", "<Types/>")
        zf.writestr("word/document.xml", "<w:document/>")
    assert validate_docx_archive(str(clean_docx)) == os.path.abspath(str(clean_docx))


def test_parse_page_range_rejects_huge_out_of_bounds_without_dos():
    t0 = time.perf_counter()
    with pytest.raises(IndexError):
        parse_page_range("1-999999999", 10)
    elapsed = time.perf_counter() - t0
    assert elapsed < 0.2


def test_editor_apply_and_save_uses_locked_snapshot_atomically(tmp_path):
    pdf_a = tmp_path / "a.pdf"
    pdf_b = tmp_path / "b.pdf"

    with fitz.open() as d:
        d.new_page(width=400, height=400)
        raw_a = d.tobytes()
    pdf_a.write_bytes(raw_a)
    pdf_b.write_bytes(b"original-b-untouched")

    # Construct lightweight EditorFrame instance without Tk mainloop
    editor = EditorFrame.__new__(EditorFrame)
    editor._save_lock = threading.Lock()
    editor.current_filepath = str(pdf_b)  # Simulate user switching files before save executes

    texts_snapshot = {
        0: {
            "txt_1_0": {
                "text": "SnapshotText",
                "orig_pos": (50, 50),
                "color": "#000000",
                "size": 14,
            }
        }
    }

    editor._apply_and_save(
        str(pdf_a),
        raw_a,
        {0: {}},
        {0: {}},
        texts_snapshot,
        notify_ui=False,
    )

    # pdf_b must not be touched even though editor.current_filepath points to pdf_b
    assert pdf_b.read_bytes() == b"original-b-untouched"
    with fitz.open(str(pdf_a)) as reopened:
        assert "SnapshotText" in reopened[0].get_text()
