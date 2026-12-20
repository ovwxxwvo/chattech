import shutil
import subprocess


class ClipboardReadError(RuntimeError):
    pass


def _run_command(command, timeout=5):
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except FileNotFoundError as error:
        raise ClipboardReadError(f"command not found: {command[0]}") from error
    except subprocess.TimeoutExpired as error:
        raise ClipboardReadError(f"command timed out: {command[0]}") from error
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip() or command[0]
        raise ClipboardReadError(message)
    return result.stdout


def read_clipboard(timeout=5):
    timeout_value = float(timeout)
    if timeout_value <= 0:
        raise ClipboardReadError("timeout must be greater than zero")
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
    errors = []
    for command in commands:
        try:
            return _run_command(command, timeout=timeout_value)
        except ClipboardReadError as error:
            errors.append(str(error))
            continue
    if errors:
        raise ClipboardReadError(errors[-1])
    raise ClipboardReadError("no supported clipboard command available")
