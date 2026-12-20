import asyncio
import wave
from pathlib import Path

from wyoming.asr import Transcribe, Transcript
from wyoming.audio import AudioChunk, AudioStart, AudioStop
from wyoming.client import AsyncTcpClient
from wyoming.error import Error as WyomingError
from wyoming.info import Describe, Info
from wyoming.tts import Synthesize, SynthesizeVoice


class WyomingClientError(RuntimeError):
    pass


async def _read_expected_event(client, event_type, parser):
    while True:
        event = await client.read_event()
        if event is None:
            raise WyomingClientError(f"connection closed while waiting for {event_type}")
        if WyomingError.is_type(event.type):
            error = WyomingError.from_event(event)
            message = error.text
            if error.code:
                message = f"{error.code}: {message}"
            raise WyomingClientError(message)
        if parser.is_type(event.type):
            return parser.from_event(event)


async def transcribe_wav(
    wav_path,
    host="127.0.0.1",
    port=10300,
    language=None,
    connect_timeout=10,
    read_timeout=180,
):
    path = Path(wav_path)
    async with AsyncTcpClient(
        host, port, connect_timeout=connect_timeout, read_timeout=read_timeout
    ) as client:
        await client.write_event(Describe().event())
        info = await _read_expected_event(client, "info", Info)
        if not info.asr:
            raise WyomingClientError("no asr program advertised")
        program = info.asr[0]
        if not program.installed:
            raise WyomingClientError("asr program is not installed")
        if not program.models:
            raise WyomingClientError("asr program has no models")
        model = program.models[0]
        if not model.installed:
            raise WyomingClientError("asr model is not installed")

        with wave.open(str(path), "rb") as wav_file:
            rate = wav_file.getframerate()
            width = wav_file.getsampwidth()
            channels = wav_file.getnchannels()
            frames = wav_file.readframes(wav_file.getnframes())

        await client.write_event(Transcribe(language=language).event())
        await client.write_event(
            AudioStart(rate=rate, width=width, channels=channels).event()
        )
        chunk_size = max(width * channels, rate * width * channels // 2)
        for offset in range(0, len(frames), chunk_size):
            await client.write_event(
                AudioChunk(
                    rate=rate,
                    width=width,
                    channels=channels,
                    audio=frames[offset : offset + chunk_size],
                ).event()
            )
        await client.write_event(AudioStop().event())

        transcript = await _read_expected_event(client, "transcript", Transcript)
        return transcript.text


async def synthesize_text(
    text,
    output_path,
    host="127.0.0.1",
    port=10200,
    voice_name=None,
    connect_timeout=10,
    read_timeout=180,
):
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    async with AsyncTcpClient(
        host, port, connect_timeout=connect_timeout, read_timeout=read_timeout
    ) as client:
        await client.write_event(Describe().event())
        info = await _read_expected_event(client, "info", Info)
        if not info.tts:
            raise WyomingClientError("no tts program advertised")
        program = info.tts[0]
        if not program.installed:
            raise WyomingClientError("tts program is not installed")
        voice = None
        if voice_name:
            voice = next((item for item in program.voices if item.name == voice_name), None)
            if voice is None:
                raise WyomingClientError(f"voice not advertised: {voice_name}")
            if not voice.installed:
                raise WyomingClientError(f"voice is not installed: {voice_name}")
        synthesize = Synthesize(text=text)
        if voice_name:
            synthesize = Synthesize(text=text, voice=SynthesizeVoice(name=voice_name))
        await client.write_event(synthesize.event())

        audio_start = None
        audio_chunks = []
        while True:
            event = await client.read_event()
            if event is None:
                break
            if WyomingError.is_type(event.type):
                error = WyomingError.from_event(event)
                message = error.text
                if error.code:
                    message = f"{error.code}: {message}"
                raise WyomingClientError(message)
            if AudioStart.is_type(event.type):
                audio_start = AudioStart.from_event(event)
            elif AudioChunk.is_type(event.type):
                chunk = AudioChunk.from_event(event)
                if audio_start is None:
                    raise WyomingClientError("audio chunk before audio start")
                if (chunk.rate, chunk.width, chunk.channels) != (
                    audio_start.rate,
                    audio_start.width,
                    audio_start.channels,
                ):
                    raise WyomingClientError("audio chunk format changed")
                audio_chunks.append(chunk.audio)
            elif AudioStop.is_type(event.type):
                break

        if audio_start is None:
            raise WyomingClientError("missing audio start event")
        if not audio_chunks:
            raise WyomingClientError("no audio chunks received")

        audio_bytes = b"".join(audio_chunks)
        with wave.open(str(output), "wb") as wav_file:
            wav_file.setnchannels(audio_start.channels)
            wav_file.setsampwidth(audio_start.width)
            wav_file.setframerate(audio_start.rate)
            wav_file.writeframes(audio_bytes)
        return str(output)


def transcribe_wav_sync(*args, **kwargs):
    return asyncio.run(transcribe_wav(*args, **kwargs))


def synthesize_text_sync(*args, **kwargs):
    return asyncio.run(synthesize_text(*args, **kwargs))
