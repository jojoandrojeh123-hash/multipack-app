import subprocess
from pathlib import Path


TOOL = {
    "id": "app-launcher",
    "name": "App Launcher",
    "category": "launcher",
    "description": "Launch an application by its full local path (without a shell).",
}


def run():
    path = Path(input("Application path: ").strip().strip('"')).expanduser()
    if not path.is_file():
        print("That application file does not exist.")
        return
    subprocess.Popen([str(path)], shell=False)
    print(f"Started {path.name}.")