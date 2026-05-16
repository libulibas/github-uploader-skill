"""Example (needs GITHUB_TOKEN + GITHUB_USERNAME)."""
from github_uploader import GitHubUploader
gh = GitHubUploader()
gh.create_repo("github-uploader-skill-demo", "made by the skill")
print(gh.put_files("github-uploader-skill-demo", {"README.md": "# demo\n"}))
