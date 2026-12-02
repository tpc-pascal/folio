"""Tests for the GitHub Actions workflows."""

from __future__ import annotations

from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"


def test_space_deploy_ships_the_library_assets():
    workflow = (WORKFLOWS / "hf-space.yml").read_text(encoding="utf-8")

    assert "unzip -o materials.zip" in workflow
    assert "for attempt in $(seq 1 6); do" in workflow
    assert "refusing to deploy an empty bookshelf" in workflow
    assert "for asset in books images; do" in workflow
    assert 'cp -r "$asset" "$TEMP_DIR/"' in workflow
