from dataclasses import dataclass
from pathlib import Path


@dataclass
class AgentConfig:
    """Configuration for CathAgent."""

    name: str = "CathAgent"
    storage_path: Path = Path("./data")


def load_config() -> AgentConfig:
    # Extend later to read from env, files, etc.
    cfg = AgentConfig()
    cfg.storage_path.mkdir(parents=True, exist_ok=True)
    return cfg

