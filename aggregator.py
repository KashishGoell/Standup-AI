import os, sys
sys.path.append(os.path.dirname(__file__))
from db.database import fetch_todays_events
from collections import Counter

def aggregate():
    data = fetch_todays_events()

    # Shell: count and dedupe commands
    commands = [row[0] for row in data["shell"]]
    command_counts = Counter(commands)
    top_commands = command_counts.most_common(15)

    # Files: dedupe by filepath, keep unique
    file_paths = list(dict.fromkeys([row[0] for row in data["files"]]))

    # Git: all commits
    git_events = data["git"]

    summary = {
        "top_commands": top_commands,
        "files_edited": file_paths[:20],
        "git_commits": [(row[0], row[1], row[2]) for row in git_events]
    }
    return summary

if __name__ == "__main__":
    result = aggregate()
    print("\n=== TODAY'S ACTIVITY ===")
    print("\nTop Commands:")
    for cmd, count in result["top_commands"]:
        print(f"  {count}x  {cmd}")
    print("\nFiles Edited:")
    for f in result["files_edited"]:
        print(f"  {f}")
    print("\nGit Commits:")
    for repo, etype, detail in result["git_commits"]:
        print(f"  {detail}  ({os.path.basename(repo)})")