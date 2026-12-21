
import os
from pathlib import Path
from dotenv import load_dotenv
from github import Github, Auth

# Find the root project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from the project root
load_dotenv(BASE_DIR / ".env", override=True)

# Read environment variables
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPOSITORY = os.getenv("GITHUB_REPOSITORY")


def get_github_client():
    if not GITHUB_TOKEN:
        raise ValueError("Github_Token is missing from .env")

    auth = Auth.Token(GITHUB_TOKEN)
    return Github(auth=auth)

def get_repository():
    if not GITHUB_REPOSITORY:
        raise ValueError("GITHUB_REPOSITORY is missing from .env")

    github = get_github_client()

    return github.get_repo(GITHUB_REPOSITORY)

def get_pull_request(pr_number):
    repo = get_repository()
    return repo.get_pull(pr_number)

def get_changed_files(pr_number):
    pull = get_pull_request(pr_number)
    changed_files = []
    for file in pull.get_files():
        get_changed_files.append({
            "filename" : file.filename,
            "status" : file.status,
            "additions" : file.additions,
            "deletions" : file.deletions,
            "patch" : file.patch
        })
    return changed_files 
