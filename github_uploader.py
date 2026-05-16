"""github-uploader-skill implementation."""
import base64, os
import requests
from dotenv import load_dotenv
load_dotenv()
API = "https://api.github.com"

class GitHubUploader:
    def __init__(self, token=None, username=None):
        self.token = token or os.environ["GITHUB_TOKEN"]
        self.user = username or os.environ["GITHUB_USERNAME"]
        self.s = requests.Session()
        self.s.headers.update({"Authorization": f"token {self.token}",
                               "Accept": "application/vnd.github+json"})

    def create_repo(self, name, description="", private=False):
        r = self.s.post(f"{API}/user/repos", json={
            "name": name, "description": description, "private": private})
        return "exists" if r.status_code == 422 else r.json()

    def _sha(self, repo, path):
        r = self.s.get(f"{API}/repos/{self.user}/{repo}/contents/{path}")
        return r.json().get("sha") if r.status_code == 200 else None

    def put_files(self, repo, files, message="add files"):
        done = []
        for path, content in files.items():
            payload = {"message": message,
                       "content": base64.b64encode(content.encode()).decode()}
            sha = self._sha(repo, path)
            if sha:
                payload["sha"] = sha
            self.s.put(f"{API}/repos/{self.user}/{repo}/contents/{path}",
                       json=payload).raise_for_status()
            done.append(path)
        return done
