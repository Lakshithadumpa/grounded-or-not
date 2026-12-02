
import pytest
from document_loader import load_reference


def test_load_txt_file(tmp_path):
    file = tmp_path / "policy.txt"
    file.write_text(
        "Customers can return products within 30 days.",
        encoding="utf-8"
    )

    result = load_reference(file)

    assert "30 days" in result


def test_unsupported_file():
    with pytest.raises(ValueError):
        load_reference("policy.docx")


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_reference("missing.txt")


def test_empty_txt_file(tmp_path):
    file = tmp_path / "empty.txt"
    file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        load_reference(file)
