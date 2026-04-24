import os, sys, time, subprocess
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from db.database import insert_git_event

WATCH_DIRS = [r"C:\projects"]

def find_git_repos(base_dirs):
    repos = []
    for base in base_dirs:
        if not os.path.exists(base):
            continue
        for root, dirs, _ in os.walk(base):
            if ".git" in dirs:
                repos.append(root)
            dirs[:] = [d for d in dirs if d not in {"node_modules", "venv", ".venv", "__pycache__"}]
    return repos

def get_latest_commit(repo_path):
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--pretty=%H|%s"],
            cwd=repo_path, capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except:
        pass
    return None

def get_current_branch(repo_path):
    try:
        result = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=repo_path, capture_output=True, text=True, timeout=5
        )
        return result.stdout.strip() or "main"
    except:
        return "unknown"

def collect_git_activity():
    print("[Git] Watching git repos...")
    last_commits = {}
    while True:
        repos = find_git_repos(WATCH_DIRS)
        for repo in repos:
            commit = get_latest_commit(repo)
            if commit and commit != last_commits.get(repo):
                parts = commit.split("|")
                msg = parts[1] if len(parts) > 1 else commit
                branch = get_current_branch(repo)
                insert_git_event(repo, "commit", f"[{branch}] {msg}")
                print(f"[Git] New commit in {os.path.basename(repo)}: {msg}")
                last_commits[repo] = commit
        time.sleep(60)

if __name__ == "__main__":
    collect_git_activity()