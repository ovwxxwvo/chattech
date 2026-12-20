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


def play_audio(audio_path):
    path = Path(audio_path)
    if not path.exists():
        raise WorkflowError(f"audio file not found: {path}")
    commands = []
    if shutil.which("paplay"):
        commands.append(["paplay", str(path)])
    if shutil.which("pw-play"):
        commands.append(["pw-play", str(path)])
    if shutil.which("aplay"):
        commands.append(["aplay", "-q", str(path)])
    if shutil.which("ffplay"):
        commands.append(["ffplay", "-nodisp", "-autoexit", "-loglevel", "error", str(path)])
    for command in commands:
        result = subprocess.run(command, check=False, capture_output=True, text=True)
        if result.returncode == 0:
            return str(path)
    raise WorkflowError("no supported audio player command available")


def run_once(
    record_seconds=5,
    sample_rate=16000,
    channels=1,
    stt_host="127.0.0.1",
    stt_port=10300,
    stt_language="en",
    tts_host="127.0.0.1",
    tts_port=10200,
    tts_voice=None,
    model=None,
    agent=None,
    session=None,
    opencode_cwd=None,
    opencode_timeout=120,
    output_dir=None,
):
    base_dir = Path(output_dir) if output_dir else Path(tempfile.mkdtemp(prefix="chattech-workflow-"))
    base_dir.mkdir(parents=True, exist_ok=True)
    input_audio_path = base_dir / "question.wav"
    output_audio_path = base_dir / "answer.wav"

    clipboard_text = read_clipboard()
    record_audio(
        input_audio_path,
        duration_seconds=record_seconds,
        sample_rate=sample_rate,
        channels=channels,
    )
    question_text = transcribe_wav_sync(
        input_audio_path,
        host=stt_host,
        port=stt_port,
        language=stt_language,
    )
    prompt = build_prompt(clipboard_text, question_text)
    answer_text = ask_opencode(
        prompt,
        model=model,
        agent=agent,
        session=session,
        cwd=opencode_cwd,
        timeout=opencode_timeout,
    )
    speech_text = sanitize_text_for_tts(answer_text)
    synthesize_text_sync(
        speech_text,
        output_audio_path,
        host=tts_host,
        port=tts_port,
        voice_name=tts_voice,
    )
    play_audio(output_audio_path)
    return {
        "clipboard_text": clipboard_text,
        "question_text": question_text,
        "prompt": prompt,
        "answer_text": answer_text,
        "speech_text": speech_text,
        "input_audio_path": str(input_audio_path),
        "output_audio_path": str(output_audio_path),
    }
