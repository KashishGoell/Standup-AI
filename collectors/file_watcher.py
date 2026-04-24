import sys
import os
import time

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from db.database import insert_file_event

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

IGNORE_DIRS = {".git", "node_modules", "__pycache__", "venv", ".venv", ".idea", ".vscode"}
IGNORE_EXTS = {".pyc", ".log", ".db", ".sqlite", ".tmp", ".cache"}

# Watches your entire projects folder
WATCH_PATH = r"C:\projects"

class FileChangeHandler(FileSystemEventHandler):
    def should_ignore(self, path):
        for part in path.split(os.sep):
            if part in IGNORE_DIRS:
                return True
        if os.path.splitext(path)[1] in IGNORE_EXTS:
            return True
        return False

    def on_modified(self, event):
        if not event.is_directory and not self.should_ignore(event.src_path):
            insert_file_event(event.src_path, "modified")
            print(f"[Files] Modified: {event.src_path}")

    def on_created(self, event):
        if not event.is_directory and not self.should_ignore(event.src_path):
            insert_file_event(event.src_path, "created")
            print(f"[Files] Created: {event.src_path}")

def collect_file_activity():
    print(f"[Files] Watching: {WATCH_PATH}")
    observer = Observer()
    observer.schedule(FileChangeHandler(), WATCH_PATH, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    collect_file_activity()