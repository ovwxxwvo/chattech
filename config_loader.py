import tomllib
from dataclasses import dataclass
from pathlib import Path

DEFAULT_CONFIG_PATH = Path(__file__).with_name("config.toml")


@dataclass(frozen=True)
class ModelConfig:
    root_dir: Path
    stt_name: str
    tts_name: str


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> ModelConfig:
    with path.open("rb") as config_file:
        data = tomllib.load(config_file)
    models = data["models"]
    return ModelConfig(
        root_dir=Path(models["root_dir"]),
        stt_name=models["stt_name"],
        tts_name=models["tts_name"],
    )
