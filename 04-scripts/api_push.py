# -*- coding: utf-8 -*-
"""当 git CLI 的 github.com 通道不可用时，用 GitHub REST API (api.github.com) 
把本地相对远程 HEAD 的文件差异推成一个新 commit。"""
import json, base64, subprocess, urllib.request, urllib.error, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import os
TOKEN = os.environ.get("GH_TOKEN", "")  # 从环境变量读取，禁止硬编码
if not TOKEN:
    raise SystemExit("请先设置环境变量 GH_TOKEN（本地推送用，切勿写入仓库）")
OWNER, REPO, BRANCH = "2585028846tt", "pop-design-1950-1970", "main"
API = "https://api.github.com"
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "kb-api-push",
}

def call(method, path, data=None):
    url = API + path
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(url, data=body, headers=HEADERS, method=method)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            err = e.read().decode("utf-8", "replace")
            raise RuntimeError(f"HTTP {e.code} {method} {path}: {err[:400]}")
        except Exception as e:
            if attempt == 2:
                raise
    raise RuntimeError("retry failed")

# 1. 远程当前 ref / commit / tree
ref = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")
remote_sha = ref["object"]["sha"]
commit = call("GET", f"/repos/{OWNER}/{REPO}/git/commits/{remote_sha}")
base_tree = commit["tree"]["sha"]
print("remote HEAD", remote_sha[:8], "base tree", base_tree[:8])

# 2. 本地相对远程的差异文件
diff = subprocess.check_output(
    ["git", "diff", "--name-status", remote_sha, "HEAD"],
    cwd=ROOT, text=True).strip().split("\n")
changes = []
for line in diff:
    if not line.strip():
        continue
    parts = line.split("\t")
    status, path = parts[0], parts[-1]
    if status.startswith("D"):
        changes.append((path, None))
    else:
        changes.append((path, (ROOT / path).read_bytes()))
print("changed files:", len(changes))

# 3. 为每个文件建 blob，构造 tree entries
tree_entries = []
for path, content in changes:
    if content is None:
        tree_entries.append({"path": path, "mode": "100644", "type": "blob", "sha": None})
        continue
    b = call("POST", f"/repos/{OWNER}/{REPO}/git/blobs", {
        "content": base64.b64encode(content).decode("ascii"),
        "encoding": "base64",
    })
    tree_entries.append({"path": path, "mode": "100644", "type": "blob", "sha": b["sha"]})
print("blobs created:", len(tree_entries))

# 4. 建新 tree（删除项用 sha=null）
new_tree = call("POST", f"/repos/{OWNER}/{REPO}/git/trees", {
    "base_tree": base_tree,
    "tree": tree_entries,
})
print("new tree", new_tree["sha"][:8])

# 5. 建 commit
new_commit = call("POST", f"/repos/{OWNER}/{REPO}/git/commits", {
    "message": "expand: KU 24→82, formal relations 22→65, 九类齐全",
    "tree": new_tree["sha"],
    "parents": [remote_sha],
})
print("new commit", new_commit["sha"][:8])

# 6. 更新 ref
updated = call("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/{BRANCH}", {
    "sha": new_commit["sha"],
    "force": False,
})
print("ref updated ->", updated["object"]["sha"][:8])
print("PUSH_OK")
