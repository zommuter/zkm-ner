"""Spec tests for roadmap:df05 — single-source the plugin version.

Four version carriers exist today and have drifted: pyproject.toml (via package
metadata), repo-root plugin.yaml, src/zkm_ner/plugin.yaml, and the
PLUGIN_VERSION constant in zkm_ner.convert. The package metadata (pyproject) is
canonical; everything else must match it. See ROADMAP.md id:df05,
ARCHITECTURE.md §11.

Note for executors: after bumping pyproject, re-run ``uv sync`` so the editable
install's metadata refreshes before running these tests.
"""

from __future__ import annotations

import importlib.metadata
import tomllib
from pathlib import Path

import yaml

_REPO_ROOT = Path(__file__).resolve().parent.parent


def _metadata_version() -> str:
    return importlib.metadata.version("zkm-ner")


def _pyproject_version() -> str:
    """The version as written in THIS tree's pyproject.toml.

    Deliberately not ``importlib.metadata``: in an editable install that reports the
    version from the last ``uv sync`` of the MAIN checkout, so a manifest that has
    drifted from this tree's pyproject can read as in-sync. See ROADMAP id:01427c.
    """
    data = tomllib.loads((_REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    return str(data["project"]["version"])


def _yaml_version(*parts: str) -> str:
    data = yaml.safe_load((_REPO_ROOT.joinpath(*parts)).read_text(encoding="utf-8"))
    return str(data["version"])


def test_plugin_version_matches_package_metadata():  # roadmap:df05
    """PLUGIN_VERSION must be derived from package metadata, not hand-copied."""
    from zkm_ner.convert import PLUGIN_VERSION

    assert PLUGIN_VERSION == _metadata_version()


def test_root_plugin_yaml_matches_package_metadata():  # roadmap:df05
    """The filesystem-discovery manifest at the repo root must carry the
    pyproject version (it has drifted before: 0.18.0 vs 0.18.1)."""
    data = yaml.safe_load((_REPO_ROOT / "plugin.yaml").read_text(encoding="utf-8"))
    assert str(data["version"]) == _metadata_version()


def test_packaged_plugin_yaml_matches_package_metadata():  # roadmap:df05
    """GUARD (green pre-implementation): the wheel-packaged manifest copy is
    currently in sync — this locks it for all future bumps."""
    data = yaml.safe_load(
        (_REPO_ROOT / "src" / "zkm_ner" / "plugin.yaml").read_text(encoding="utf-8")
    )
    assert str(data["version"]) == _metadata_version()


def test_root_plugin_yaml_matches_pyproject_file():  # roadmap:01427c
    """Metadata-independent: root plugin.yaml against THIS tree's pyproject.toml.

    The two assertions above can only see drift once the checkout has been re-synced;
    these two see it the moment a bump lands.
    """
    assert _yaml_version("plugin.yaml") == _pyproject_version()


def test_packaged_plugin_yaml_matches_pyproject_file():  # roadmap:01427c
    """Metadata-independent: the wheel-packaged copy against pyproject.toml."""
    assert _yaml_version("src", "zkm_ner", "plugin.yaml") == _pyproject_version()
