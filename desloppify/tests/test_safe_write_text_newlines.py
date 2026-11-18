"""safe_write_text keeps line endings exactly as given."""

from desloppify.base.discovery.file_paths import safe_write_text


def test_safe_write_text_does_not_translate_newlines(tmp_path):
    target = tmp_path / "Example.kt"
    safe_write_text(target, "a\nb\r\nc\n")
    assert target.read_bytes() == b"a\nb\r\nc\n"
