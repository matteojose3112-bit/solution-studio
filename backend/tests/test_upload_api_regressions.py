from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

from docx import Document
from fastapi.testclient import TestClient
from pypdf import PdfWriter

from app.main import app
from app.services.csv_tools import MAX_FILE_BYTES
from app.services.document_tools import (
    MAX_DOCX_UNCOMPRESSED_BYTES,
    MAX_DOCUMENT_BYTES,
    MAX_PDF_PAGES,
    MAX_TEXT_CHARACTERS,
    DocumentProcessingError,
    extract_document,
)

client = TestClient(app)


def test_csv_upload_rejects_empty_content() -> None:
    response = client.post(
        "/api/data/inspect",
        files={"file": ("empty.csv", b"", "text/csv")},
    )
    assert response.status_code == 422
    assert "empty" in response.json()["detail"].lower()


def test_csv_upload_rejects_invalid_utf8() -> None:
    response = client.post(
        "/api/data/inspect",
        files={"file": ("invalid.csv", b"name\n\xff", "text/csv")},
    )
    assert response.status_code == 422
    assert "UTF-8" in response.json()["detail"]


def test_csv_upload_rejects_malformed_quoting() -> None:
    response = client.post(
        "/api/data/inspect",
        files={"file": ("malformed.csv", b'name\n"unterminated', "text/csv")},
    )
    assert response.status_code == 422


def test_csv_upload_rejects_file_over_limit() -> None:
    response = client.post(
        "/api/data/inspect",
        files={"file": ("large.csv", b"x" * (MAX_FILE_BYTES + 1), "text/csv")},
    )
    assert response.status_code == 413


def test_csv_upload_accepts_file_at_exact_size_limit() -> None:
    # Keep every individual CSV field below Python's default csv field-size limit.
    row_sizes = [125_000] * 41
    row_sizes.append(MAX_FILE_BYTES - len(b"value\n") - sum(row_sizes) - len(row_sizes))
    content = b"value\n" + b"\n".join(b"x" * size for size in row_sizes)
    assert len(content) == MAX_FILE_BYTES

    response = client.post(
        "/api/data/inspect",
        files={"file": ("boundary.csv", content, "text/csv")},
    )
    assert response.status_code == 200
    assert response.json()["row_count"] == len(row_sizes)


def test_csv_upload_disambiguates_duplicate_headers_at_api_boundary() -> None:
    response = client.post(
        "/api/data/inspect",
        files={"file": ("duplicates.csv", b"email,email\na@example.com,b@example.com\n", "text/csv")},
    )
    assert response.status_code == 200
    assert [column["name"] for column in response.json()["columns"]] == ["email", "email_2"]


def test_document_upload_rejects_file_over_limit() -> None:
    response = client.post(
        "/api/documents/extract",
        files={"file": ("large.txt", b"x" * (MAX_DOCUMENT_BYTES + 1), "text/plain")},
    )
    assert response.status_code == 413


def test_document_upload_rejects_invalid_utf8_text() -> None:
    response = client.post(
        "/api/documents/extract",
        files={"file": ("invalid.txt", b"valid\n\xff", "text/plain")},
    )
    assert response.status_code == 422
    assert "UTF-8" in response.json()["detail"]


def test_document_upload_enforces_pdf_page_limit() -> None:
    writer = PdfWriter()
    for _ in range(MAX_PDF_PAGES + 1):
        writer.add_blank_page(width=72, height=72)
    output = BytesIO()
    writer.write(output)

    response = client.post(
        "/api/documents/extract",
        files={"file": ("too-many-pages.pdf", output.getvalue(), "application/pdf")},
    )
    assert response.status_code == 422
    assert f"{MAX_PDF_PAGES}-page limit" in response.json()["detail"]


def test_document_extraction_caps_returned_text() -> None:
    response = client.post(
        "/api/documents/extract",
        files={"file": ("long.txt", b"a" * (MAX_TEXT_CHARACTERS + 1), "text/plain")},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["character_count"] == MAX_TEXT_CHARACTERS
    assert len(payload["text"]) == MAX_TEXT_CHARACTERS
    assert payload["truncated"] is True


def test_docx_archive_expansion_limit_is_enforced_before_parsing() -> None:
    original = BytesIO()
    Document().save(original)
    expanded = BytesIO()
    with ZipFile(BytesIO(original.getvalue())) as source:
        with ZipFile(expanded, "w", compression=ZIP_DEFLATED) as target:
            for item in source.infolist():
                target.writestr(item.filename, source.read(item.filename))
            target.writestr("oversized.bin", b"0" * (MAX_DOCX_UNCOMPRESSED_BYTES + 1))

    try:
        extract_document("expanded.docx", expanded.getvalue())
        assert False, "Expected the DOCX expansion limit to be enforced"
    except DocumentProcessingError as exc:
        assert "25 MB" in str(exc)


def test_document_filename_is_reduced_to_basename() -> None:
    response = client.post(
        "/api/documents/extract",
        files={"file": ("../../private/notes.txt", b"synthetic note", "text/plain")},
    )
    assert response.status_code == 200
    assert response.json()["filename"] == "notes.txt"



def test_uploaded_temporary_file_is_closed_after_request(monkeypatch) -> None:
    import starlette.formparsers

    original_factory = starlette.formparsers.SpooledTemporaryFile
    uploaded_files = []

    def track_spooled_file(*args, **kwargs):
        handle = original_factory(*args, **kwargs)
        uploaded_files.append(handle)
        return handle

    monkeypatch.setattr(starlette.formparsers, "SpooledTemporaryFile", track_spooled_file)
    response = client.post(
        "/api/documents/extract",
        files={"file": ("large-synthetic.txt", b"x" * 1_100_000, "text/plain")},
    )

    assert response.status_code == 200
    assert uploaded_files
    assert all(handle.closed for handle in uploaded_files)
    assert all(handle._rolled for handle in uploaded_files)
