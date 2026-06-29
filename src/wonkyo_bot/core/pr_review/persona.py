"""Backward-compat shim — `Persona` now lives at `wonkyo_bot.core.persona`.

This re-export preserves the original import path used by handlers/tests
that landed before feature 002's generalization.
"""

from wonkyo_bot.core.persona import Persona

__all__ = ["Persona"]
