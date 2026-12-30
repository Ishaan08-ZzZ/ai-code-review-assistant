
from pathlib import Path


# Files that should not be sent for AI analysis
IGNORED_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif",
    ".svg", ".pdf", ".ico", ".lock"
}

IGNORED_FILES = {
    "package-lock.json",
    "yarn.lock",
    "poetry.lock"
}


def should_ignore_file(filename):
    """Check whether a file should be excluded."""

    path = Path(filename)

    if path.suffix.lower() in IGNORED_EXTENSIONS:
        return True

    if path.name.lower() in IGNORED_FILES:
        return True

    return False


def extract_diff(changed_files):
    """Extract relevant code changes from GitHub files."""

    extracted_changes = []

    for file in changed_files:

        filename = file["filename"]
        patch = file.get("patch")

        # Skip irrelevant files
        if should_ignore_file(filename):
            continue

        # Skip files without available text diffs
        if not patch:
            continue

        extracted_changes.append({
            "filename": filename,
            "status": file["status"],
            "additions": file["additions"],
            "deletions": file["deletions"],
            "patch": patch
        })

    return extracted_changes
