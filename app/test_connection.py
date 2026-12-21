
from app.github_client import get_repository

repo = get_repository()

print("GitHub connection successful!")
print("Repository:", repo.full_name)
print("Description:", repo.description)
print("Private:", repo.private)
