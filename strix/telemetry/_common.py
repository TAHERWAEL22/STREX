from __future__ import annotations

import logging
from importlib.metadata import PackageNotFoundError, version


logger = logging.getLogger(__name__)

# Coarse stage of the current run. Process-local: one process runs one scan.
_scan_phase = "startup"


def get_version() -> str:
    try:
        return version("strex")
    except PackageNotFoundError:
        logger.debug("strex version lookup failed", exc_info=True)
        return "unknown"


def set_scan_phase(phase: str) -> None:
    global _scan_phase  # noqa: PLW0603
    _scan_phase = phase


def get_scan_phase() -> str:
    return _scan_phase
