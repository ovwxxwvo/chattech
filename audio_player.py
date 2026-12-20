import shutil
import subprocess
from pathlib import Path


class AudioPlayerError(RuntimeError):
    pass


def play_audio(audio_path, timeout=30):
    path = Path(audio_path)
    if not path.exists():
        raise AudioPlayerError(f"audio file not found: {path}")
    timeout_value = float(timeout)
    if timeout_value <= 0:
        raise AudioPlayerError("timeout must be greater than zero")
    commands = []
    if shutil.which("paplay"):
        commands.append(["paplay", str(path)])
    if shutil.which("pw-play"):
        commands.append(["pw-play", str(path)])
    if shutil.which("aplay"):
        commands.append(["aplay", "-q", str(path)])
    if shutil.which("ffplay"):
        commands.append(["ffplay", "-nodisp", "-autoexit", "-loglevel", "error", str(path)])
    errors = []
    for command in commands:
        try:
            result = subprocess.run(
                command,
                check=False,
                capture_output=True,
                text=True,
                timeout=timeout_value,
            )
        except subprocess.TimeoutExpired:
            errors.append(f"command timed out: {command[0]}")
            continue
        if result.returncode == 0:
            return str(path)
        message = result.stderr.strip() or result.stdout.strip() or command[0]
        errors.append(message)
    if errors:
        raise AudioPlayerError(errors[-1])
    raise AudioPlayerError("no supported audio player command available")
