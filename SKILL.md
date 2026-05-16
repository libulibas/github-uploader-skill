---
name: github-uploader-skill
description: Lets Claude create GitHub repos and commit/push files via the REST API.
---

# github-uploader-skill

Lets Claude create GitHub repos and commit/push files via the REST API.

## When Claude should use this
When the user wants to publish code or push files to GitHub.

## Usage

```python
from github_uploader import GitHubUploader
gh = GitHubUploader()
gh.create_repo('demo', 'desc')
gh.put_files('demo', {'README.md': '# demo'})
```

Run the example: `python example.py`
