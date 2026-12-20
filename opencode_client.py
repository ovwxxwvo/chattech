import json
import shutil
import subprocess
from pathlib import Path


class OpenCodeClientError(RuntimeError):
    pass


def _run_command(command, cwd=None, timeout=None):
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            cwd=str(cwd) if cwd is not None else None,
            timeout=timeout,
        )
    except FileNotFoundError as error:
        raise OpenCodeClientError(f"command not found: {command[0]}") from error
    except subprocess.TimeoutExpired as error:
        raise OpenCodeClientError(f"command timed out: {command[0]}") from error
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip() or command[0]
        raise OpenCodeClientError(message)
    return result


def _extract_text_from_json(output):
    texts = []
    for line in output.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        event_type = event.get("type")
        if event_type in {"text", "message.part.text"}:
            text = event.get("text")
            if isinstance(text, str) and text:
                texts.append(text)
        part = event.get("part")
        if isinstance(part, dict):
            part_type = part.get("type")
            if part_type in {"text", "reasoning"} and isinstance(part.get("text"), str):
                texts.append(part["text"])
        message = event.get("message")
        if isinstance(message, dict):
            content = message.get("content")
            if isinstance(content, str) and content:
                texts.append(content)
            elif isinstance(content, list):
                for item in content:
                    if isinstance(item, dict) and item.get("type") == "text" and isinstance(item.get("text"), str):
                        texts.append(item["text"])
    if not texts:
        return ""
    return "\n".join(texts).strip()


def ask_opencode(
    prompt,
    model=None,
    agent=None,
    session=None,
    cwd=None,
    timeout=120,
    command_name="opencode",
    response_format="default",
):
    command_path = shutil.which(command_name) if Path(command_name).name == command_name else command_name
    if not command_path:
        raise OpenCodeClientError("opencode command not found")
    command = [str(command_path), "run"]
    if session:
        command.extend(["--session", str(session)])
    if model:
        command.extend(["--model", str(model)])
    if agent:
        command.extend(["--agent", str(agent)])
    if response_format == "json":
        command.extend(["--format", "json"])
    command.append(str(prompt))
    result = _run_command(command, cwd=cwd, timeout=timeout)
    output = result.stdout.strip()
    if response_format == "json":
        text = _extract_text_from_json(result.stdout)
        if text:
            return text
    return output
