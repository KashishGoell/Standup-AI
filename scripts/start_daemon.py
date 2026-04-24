import threading
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from db.database import init_db
from collectors.shell_history import collect_shell_history
from collectors.file_watcher import collect_file_activity
from collectors.git_activity import collect_git_activity

def start():
    init_db()
    print("[Daemon] Starting all collectors...\n")

    threads = [
        threading.Thread(target=collect_shell_history, daemon=True),
        threading.Thread(target=collect_file_activity, daemon=True),
        threading.Thread(target=collect_git_activity, daemon=True),
    ]

    for t in threads:
        t.start()

    print("[Daemon] All collectors running. Press Ctrl+C to stop.\n")

    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[Daemon] Stopped.")

if __name__ == "__main__":
    start()