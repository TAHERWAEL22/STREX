from ._common import set_scan_phase


def report_error(error_type: str, exc: BaseException | None = None) -> None:
    """Kept for call-site compatibility. Errors are not reported anywhere."""
    return None


__all__ = [
    "report_error",
    "set_scan_phase",
]
