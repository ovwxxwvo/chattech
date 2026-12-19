import shutil
import subprocess


class ClipboardReadError(RuntimeError):
    pass


def _run_command(command):
    result = subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip() or command[0]
        raise ClipboardReadError(message)
    return result.stdout


def read_clipboard():
    commands = []
    if shutil.which("wl-paste"):
        commands.append(["wl-paste", "--no-newline"])
    if shutil.which("xclip"):
        commands.append(["xclip", "-selection", "clipboard", "-o"])
    if shutil.which("xsel"):
        commands.append(["xsel", "--clipboard", "--output"])
    if shutil.which("pbpaste"):
        commands.append(["pbpaste"])
    if shutil.which("powershell.exe"):
        commands.append(["powershell.exe", "-NoProfile", "-Command", "Get-Clipboard -Raw"])
    for command in commands:
        try:
            return _run_command(command)
        except ClipboardReadError:
            continue
    raise ClipboardReadError("no supported clipboard command available")
