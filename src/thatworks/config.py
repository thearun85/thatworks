"""Configuration paths and constants for thatworks."""

from pathlib import Path

import platformdirs

CONFIG_DIR: Path = platformdirs.user_config_path("thatworks")
CREDENTIALS_FILE: Path = CONFIG_DIR / "credentials.toml"


def ensure_config_dir() -> None:
    """Create the config directory if it doesn't exist, with owner-only perms."""
    CONFIG_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
