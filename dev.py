import subprocess
import sys
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class ReloadHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.src_path.endswith(".py"):
            print("Code changed. Restarting...")
            restart_app()

def restart_app():
    global process

    if process:
        process.terminate()

    process = subprocess.Popen([sys.executable, "interface.py"])

process = None

observer = Observer()
observer.schedule(ReloadHandler(), ".", recursive=False)
observer.start()

restart_app()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()
    if process:
        process.terminate()

observer.join()