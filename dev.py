# apologies to the hackatime people or anyone reading this in hack club. this script was made with AI to automate hot code changes in interface.py
# idk waht the rules are againt AI use in any of the ysws thingies, but yeah. simple chatgpt stuff eventually i learn what all this code does. all i know is that
# most of the time it works, but if i do some dickery sometimes it doesnt.

import difflib
import re
import subprocess
import sys
import time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

interface_path = Path(__file__).with_name("interface.py")
previous_interface = interface_path.read_text(encoding="utf-8") if interface_path.exists() else ""

class ReloadHandler(FileSystemEventHandler):
    def on_modified(self, event):
        global previous_interface

        if Path(event.src_path).resolve() == interface_path.resolve():
            try:
                current_interface = interface_path.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                return

            changed_lines = sum(
                len(old_lines) + len(new_lines)
                for tag, old_start, old_end, new_start, new_end in difflib.SequenceMatcher(
                    a=previous_interface.splitlines(), b=current_interface.splitlines()
                ).get_opcodes()
                if tag != "equal"
                for old_lines, new_lines in [
                    (previous_interface.splitlines()[old_start:old_end], current_interface.splitlines()[new_start:new_end])
                ]
            )
            previous_interface = current_interface

            if changed_lines > 10:
                updated_interface, count = re.subn(
                    r'(?m)^(\s*versions\s*=\s*)([\'\"])(\d+)\.(\d+)\.(\d+)([\'\"])',
                    lambda match: f"{match.group(1)}{match.group(2)}{match.group(3)}.{match.group(4)}.{int(match.group(5)) + 1}{match.group(6)}",
                    current_interface,
                    count=1,
                )
                if count:
                    interface_path.write_text(updated_interface, encoding="utf-8")
                    previous_interface = updated_interface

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