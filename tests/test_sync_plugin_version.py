"""Tests for scripts/sync-plugin-version.py (roadmap:01427c, acceptance 5 and 6)."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import yaml

_REPO_ROOT = Path(__file__).resolve().parent.parent
_SCRIPT = _REPO_ROOT / "scripts" / "sync-plugin-version.py"


def _plant(tmp_path: Path, pyproject_version: str, yaml_version: str) -> Path:
    (tmp_path / "src" / "zkm_ner").mkdir(parents=True)
    (tmp_path / "pyproject.toml").write_text(
        f'[project]\nname = "zkm-ner"\nversion = "{pyproject_version}"\n', encoding="utf-8"
    )
    body = f"name: ner\nversion: {yaml_version}\nkind: amender\ndescription: >\n  keep me\n"
    (tmp_path / "plugin.yaml").write_text(body, encoding="utf-8")
    (tmp_path / "src" / "zkm_ner" / "plugin.yaml").write_text(body, encoding="utf-8")
    return tmp_path


def _run(root: Path) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ, ZKM_NER_ROOT=str(root))
    return subprocess.run(
        [sys.executable, str(_SCRIPT), "9.9.9", "patch"],
        capture_output=True, text=True, env=env, check=False,
    )


def test_repairs_drifted_copies_then_is_noop(tmp_path):  # roadmap:01427c
    root = _plant(tmp_path, "1.2.3", "0.0.1")
    first = _run(root)
    assert first.returncode == 0, first.stderr
    assert first.stdout.splitlines() == ["plugin.yaml", "src/zkm_ner/plugin.yaml"]
    for rel in ("plugin.yaml", "src/zkm_ner/plugin.yaml"):
        data = yaml.safe_load((root / rel).read_text(encoding="utf-8"))
        assert str(data["version"]) == "1.2.3"
        assert "keep me" in data["description"]
    second = _run(root)
    assert second.returncode == 0
    assert second.stdout == ""


def test_never_edits_pyproject(tmp_path):  # roadmap:01427c
    root = _plant(tmp_path, "1.2.3", "0.0.1")
    before = (root / "pyproject.toml").read_bytes()
    _run(root)
    assert (root / "pyproject.toml").read_bytes() == before


def test_repo_manifests_in_sync_after_sync(tmp_path):  # roadmap:01427c
    """The real tree's copies, once synced, equal pyproject (the tomllib guards)."""
    import shutil
    import tomllib

    root = tmp_path
    (root / "src" / "zkm_ner").mkdir(parents=True)
    for rel in ("pyproject.toml", "plugin.yaml", "src/zkm_ner/plugin.yaml"):
        shutil.copy(_REPO_ROOT / rel, root / rel)
    assert _run(root).returncode == 0
    want = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    for rel in ("plugin.yaml", "src/zkm_ner/plugin.yaml"):
        assert str(yaml.safe_load((root / rel).read_text(encoding="utf-8"))["version"]) == want
