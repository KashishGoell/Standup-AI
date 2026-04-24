import os, time, sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from db.database import insert_shell_event

HISTORY_FILE = os.path.expandvars(
    r"%APPDATA%\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt"
)

def collect_shell_history():
    print("[Shell] Watching PowerShell history...")
    last_count = 0
    while True:
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r", encoding="utf-8", errors="ignore") as f:
                commands = [l.strip() for l in f.readlines() if l.strip()]
            if len(commands) > last_count:
                for cmd in commands[last_count:]:
                    insert_shell_event(cmd)
                    print(f"[Shell] Logged: {cmd}")
                last_count = len(commands)
        time.sleep(30)

if __name__ == "__main__":
    collect_shell_history()