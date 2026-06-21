"""Backward-compat shim — loader lives at `wonkyo_bot.infra.persona_loader`.

Feature 002 generalized this module so `jira_triage` can reuse the same
loader. The original `PersonaLoader` API is unchanged; the import path
moved.
"""

from wonkyo_bot.infra.persona_loader import PersonaLoader

__all__ = ["PersonaLoader"]
