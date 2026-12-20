import shutil
import subprocess
import time
from pathlib import Path


class AudioRecorderError(RuntimeError):
    pass


def _run_command(command, timeout_seconds=None):
    result = subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
        timeout=timeout_seconds,
    )
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip() or command[0]
        raise AudioRecorderError(message)
    return result


def _run_timed_command(command, duration_seconds):
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        time.sleep(duration_seconds)
        process.terminate()
        try:
            stdout, stderr = process.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            stdout, stderr = process.communicate(timeout=5)
    except Exception:
        process.kill()
        process.communicate()
        raise
    if process.returncode not in (0, -15, 143):
        message = (stderr or "").strip() or (stdout or "").strip() or command[0]
        raise AudioRecorderError(message)
    return process.returncode


def record_audio(output_path, duration_seconds, sample_rate=16000, channels=1):
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    duration = float(duration_seconds)
    if duration <= 0:
        raise AudioRecorderError("duration_seconds must be greater than zero")
    duration_text = str(duration)
    rate = str(sample_rate)
    channel_count = str(channels)
    timeout_seconds = duration + 10
    commands = []
    if shutil.which("arecord"):
        commands.append(
            (
                "run",
                [
                    "arecord",
                    "-q",
                    "-d",
                    str(int(duration)) if duration.is_integer() else duration_text,
                    "-f",
                    "S16_LE",
                    "-r",
                    rate,
                    "-c",
                    channel_count,
                    "-t",
                    "wav",
                    str(output),
                ],
                timeout_seconds,
            )
        )
    if shutil.which("ffmpeg"):
        commands.append(
            (
                "run",
                [
                    "ffmpeg",
                    "-y",
                    "-loglevel",
                    "error",
                    "-f",
                    "pulse",
                    "-i",
                    "default",
                    "-t",
                    duration_text,
                    "-ac",
                    channel_count,
                    "-ar",
                    rate,
                    "-c:a",
                    "pcm_s16le",
                    str(output),
                ],
                timeout_seconds,
            )
        )
        commands.append(
            (
                "run",
                [
                    "ffmpeg",
                    "-y",
                    "-loglevel",
                    "error",
                    "-f",
                    "alsa",
                    "-i",
                    "default",
                    "-t",
                    duration_text,
                    "-ac",
                    channel_count,
                    "-ar",
                    rate,
                    "-c:a",
                    "pcm_s16le",
                    str(output),
                ],
                timeout_seconds,
            )
        )
    if shutil.which("parecord"):
        commands.append(
            (
                "timed",
                [
                    "parecord",
                    "--rate",
                    rate,
                    "--channels",
                    channel_count,
                    "--format",
                    "s16le",
                    "--file-format",
                    "wav",
                    str(output),
                ],
                duration,
            )
        )
    if shutil.which("pw-record"):
        commands.append(
            (
                "timed",
                [
                    "pw-record",
                    "--rate",
                    rate,
                    "--channels",
                    channel_count,
                    "--format",
                    "s16",
                    str(output),
                ],
                duration,
            )
        )
    errors = []
    for mode, command, value in commands:
        try:
            if output.exists():
                output.unlink()
            if mode == "run":
                _run_command(command, timeout_seconds=value)
            else:
                _run_timed_command(command, value)
        except (AudioRecorderError, subprocess.TimeoutExpired) as error:
            errors.append(str(error))
            if output.exists() and output.stat().st_size > 44:
                return str(output)
            continue
        if output.exists() and output.stat().st_size > 44:
            return str(output)
    if errors:
        raise AudioRecorderError(errors[-1])
    raise AudioRecorderError("no supported audio recorder command available")
