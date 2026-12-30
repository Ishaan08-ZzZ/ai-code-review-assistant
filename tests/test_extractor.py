
from app.diff_extractor import (
    should_ignore_file,
    extract_diff
)


def test_ignore_image():
    assert should_ignore_file("logo.png") is True


def test_ignore_lockfile():
    assert should_ignore_file("package-lock.json") is True


def test_keep_python_file():
    assert should_ignore_file("main.py") is False


def test_extract_valid_diff():

    files = [
        {
            "filename": "main.py",
            "status": "modified",
            "additions": 2,
            "deletions": 1,
            "patch": "@@ -1 +1,2 @@\n+print('Hello')"
        },
        {
            "filename": "logo.png",
            "status": "added",
            "additions": 0,
            "deletions": 0,
            "patch": None
        }
    ]

    result = extract_diff(files)

    assert len(result) == 1
    assert result[0]["filename"] == "main.py"
