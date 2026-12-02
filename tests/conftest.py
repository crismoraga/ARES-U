"""Tests marked ``native`` need the compiled mGBA shim (native/build_multi) and legally owned ROMs; they are
skipped, with a reason, on machines that do not have them (e.g. a fresh clone)."""
from __future__ import annotations

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MULTI_DLL = ROOT / "native" / "build_multi" / "ares_mgba_multi.dll"


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if MULTI_DLL.exists():
        return
    skip = pytest.mark.skip(reason="native test: build native/multi (see README) and provide your own ROMs")
    for item in items:
        if "native" in item.keywords:
            item.add_marker(skip)
