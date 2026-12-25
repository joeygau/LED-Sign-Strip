# apologies to the hackatime people or anyone reading this in hack club. this script was made with AI to automate hot code changes in interface.py
# idk waht the rules are againt AI use in any of the ysws thingies, but yeah. simple chatgpt stuff eventually i learn what all this code does. all i know is that
# most of the time it works, but if i do some dickery sometimes it doesnt.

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

observer.join() # TODO: learn this lol