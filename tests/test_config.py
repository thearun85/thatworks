"""Tests for the config module."""

import importlib
import os
from pathlib import Path

import pytest


def test_config_dir_respects_xdg_config_home(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    import thatworks.config

    importlib.reload(thatworks.config)
    assert (
        tmp_path in thatworks.config.CONFIG_DIR.parents
        or tmp_path / "thatworks" == thatworks.config.CONFIG_DIR
    )


def test_ensure_config_dir_creates_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    import thatworks.config

    importlib.reload(thatworks.config)
    thatworks.config.ensure_config_dir()
    assert thatworks.config.CONFIG_DIR.exists()
    assert thatworks.config.CONFIG_DIR.is_dir()


@pytest.mark.skipif(os.name == "nt", reason="POSIX permissions only")
def test_ensure_config_dir_uses_secure_perms(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    import thatworks.config

    importlib.reload(thatworks.config)
    thatworks.config.ensure_config_dir()
    mode = thatworks.config.CONFIG_DIR.stat().st_mode & 0o777
    assert mode == 0o700
