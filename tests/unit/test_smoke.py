"""Phase 0 smoke tests — package imports cleanly and contracts are visible."""

from __future__ import annotations

from datetime import timedelta


def test_package_imports() -> None:
    """`wonkyo_bot` and its main subpackages import without side effects."""
    import wonkyo_bot
    import wonkyo_bot.app
    import wonkyo_bot.cli
    import wonkyo_bot.core
    import wonkyo_bot.handlers
    import wonkyo_bot.infra
    import wonkyo_bot.triggers

    assert isinstance(wonkyo_bot.__version__, str)
    # Reference packages so import-only side effects are exercised.
    for pkg in (
        wonkyo_bot.app,
        wonkyo_bot.cli,
        wonkyo_bot.core,
        wonkyo_bot.handlers,
        wonkyo_bot.infra,
        wonkyo_bot.triggers,
    ):
        assert pkg.__name__.startswith("wonkyo_bot.")


def test_results_are_distinct_types() -> None:
    """Ack/Retry/DeadLetter are nominal types so pattern matching can switch on them."""
    from wonkyo_bot.core.results import Ack, DeadLetter, Retry

    assert Ack() == Ack()
    assert Retry(after_s=1.0) != Retry(after_s=2.0)
    assert DeadLetter(reason="x").reason == "x"


def test_handler_manifest_freezes() -> None:
    """Manifests are frozen dataclasses — accidental mutation is a TypeError."""
    import dataclasses

    from wonkyo_bot.core.manifest import HandlerManifest

    m = HandlerManifest(
        name="echo",
        idempotent=True,
        dedup_ttl=timedelta(days=1),
        side_effect_key=None,
        concurrency=1,
        accepts=("manual.message",),
    )

    try:
        m.name = "other"  # type: ignore[misc]
    except dataclasses.FrozenInstanceError:
        pass
    else:
        raise AssertionError("HandlerManifest must be frozen")


def test_echo_handler_manifest_visible() -> None:
    """The echo handler exposes its MANIFEST as the wiring layer expects."""
    from wonkyo_bot.handlers import echo

    assert echo.MANIFEST.name == "echo"
    assert "manual.message" in echo.MANIFEST.accepts
