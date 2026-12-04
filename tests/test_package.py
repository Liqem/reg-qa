"""Smoke test: the package imports and exposes a version string."""
import regqa


def test_version_is_semver_like() -> None:
    parts = regqa.__version__.split(".")
    assert len(parts) == 3
    assert all(p.isdigit() for p in parts)
