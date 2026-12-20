import shutil
import subprocess
import tempfile
from pathlib import Path

from audio_recorder import record_audio
from clipboard_reader import read_clipboard
from opencode_client import ask_opencode
from text_sanitizer import sanitize_text_for_tts
from wyoming_client import synthesize_text_sync, transcribe_wav_sync


class WorkflowError(RuntimeError):
    pass


def build_prompt(clipboard_text, question_text):
    clipboard_value = (clipboard_text or "").strip()
    question_value = (question_text or "").strip()
    parts = []
    if clipboard_value:
        parts.append(f"Clipboard content:\n{clipboard_value}")
    if question_value:
        parts.append(f"Question:\n{question_value}")
    if not parts:
        raise WorkflowError("clipboard content and question are both empty")
    return "\n\n".join(parts)


def play_audio(audio_path, timeout=30):
    path = Path(audio_path)
    if not path.exists():
        raise WorkflowError(f"audio file not found: {path}")
    timeout_value = float(timeout)
    if timeout_value <= 0:
        raise WorkflowError("timeout must be greater than zero")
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
        except subprocess.TimeoutExpired as error:
            errors.append(f"command timed out: {command[0]}")
            continue
        if result.returncode == 0:
            return str(path)
        message = result.stderr.strip() or result.stdout.strip() or command[0]
        errors.append(message)
    if errors:
        raise WorkflowError(errors[-1])
    raise WorkflowError("no supported audio player command available")


def run_once(
    record_seconds=5,
    sample_rate=16000,
    channels=1,
    stt_host="127.0.0.1",
    stt_port=10300,
    stt_language="en",
    stt_connect_timeout=10,
    stt_read_timeout=180,
    tts_host="127.0.0.1",
    tts_port=10200,
    tts_voice=None,
    tts_connect_timeout=10,
    tts_read_timeout=180,
    model=None,
    agent=None,
    session=None,
    opencode_cwd=None,
    opencode_timeout=120,
    playback_timeout=30,
    clipboard_timeout=5,
    output_dir=None,
):
    base_dir = Path(output_dir) if output_dir else Path(tempfile.mkdtemp(prefix="chattech-workflow-"))
    base_dir.mkdir(parents=True, exist_ok=True)
    input_audio_path = base_dir / "question.wav"
    output_audio_path = base_dir / "answer.wav"

    try:
        clipboard_text = read_clipboard(timeout=clipboard_timeout)
    except Exception as error:
        raise WorkflowError(f"clipboard read failed: {error}") from error
    try:
        record_audio(
            input_audio_path,
            duration_seconds=record_seconds,
            sample_rate=sample_rate,
            channels=channels,
        )
    except Exception as error:
        raise WorkflowError(f"audio recording failed: {error}") from error
    try:
        question_text = transcribe_wav_sync(
            input_audio_path,
            host=stt_host,
            port=stt_port,
            language=stt_language,
            connect_timeout=stt_connect_timeout,
            read_timeout=stt_read_timeout,
        )
    except Exception as error:
        raise WorkflowError(f"speech to text failed: {error}") from error
    prompt = build_prompt(clipboard_text, question_text)
    try:
        answer_text = ask_opencode(
            prompt,
            model=model,
            agent=agent,
            session=session,
            cwd=opencode_cwd,
            timeout=opencode_timeout,
        )
    except Exception as error:
        raise WorkflowError(f"opencode request failed: {error}") from error
    speech_text = sanitize_text_for_tts(answer_text)
    if not speech_text:
        raise WorkflowError("sanitized speech text is empty")
    try:
        synthesize_text_sync(
            speech_text,
            output_audio_path,
            host=tts_host,
            port=tts_port,
            voice_name=tts_voice,
            connect_timeout=tts_connect_timeout,
            read_timeout=tts_read_timeout,
        )
    except Exception as error:
        raise WorkflowError(f"text to speech failed: {error}") from error
    try:
        play_audio(output_audio_path, timeout=playback_timeout)
    except Exception as error:
        raise WorkflowError(f"audio playback failed: {error}") from error
    return {
        "clipboard_text": clipboard_text,
        "question_text": question_text,
        "prompt": prompt,
        "answer_text": answer_text,
        "speech_text": speech_text,
        "input_audio_path": str(input_audio_path),
        "output_audio_path": str(output_audio_path),
    }
