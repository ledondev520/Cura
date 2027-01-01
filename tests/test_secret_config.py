from pathlib import Path


ROOT = Path(__file__).parents[1]


def test_local_env_file_is_ignored_and_example_has_no_live_key():
    ignore_lines = (ROOT / ".gitignore").read_text().splitlines()
    example = (ROOT / ".env.example").read_text()

    assert ".env" in ignore_lines
    assert "GOOGLE_API_KEY=your-google-api-key" in example
    assert not (ROOT / ".env").exists()
