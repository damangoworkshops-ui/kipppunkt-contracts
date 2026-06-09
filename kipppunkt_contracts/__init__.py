"""kipppunkt_contracts — geteilte Verträge (Tier 1 ↔ Tier 2).

Versionierter, einziger geteilter Abhängigkeitspunkt. Breaking Changes erhöhen
die MAJOR-Version (siehe VERSION) und werden im WORKLOG als ADR dokumentiert.
"""

from __future__ import annotations

from .enums import (
    FreeTextMode,
    Intensity,
    LegalStatus,
    LightingTemperature,
    Mechanism,
    PersonaEmotion,
    PersonaId,
    Profile,
    RightDisplayMode,
    SessionPhase,
)
from .models import (
    Choice,
    DisplayFrame,
    Effect,
    Partner,
    PersonaPayload,
    Program,
    ProtectionState,
    RevealResult,
    Scenario,
    SensorEvent,
    Vote,
)

__version__ = "0.3.0"

__all__ = [
    "FreeTextMode",
    "Intensity",
    "LegalStatus",
    "LightingTemperature",
    "Mechanism",
    "PersonaEmotion",
    "PersonaId",
    "Profile",
    "RightDisplayMode",
    "SessionPhase",
    "Choice",
    "DisplayFrame",
    "Effect",
    "Partner",
    "PersonaPayload",
    "Program",
    "ProtectionState",
    "RevealResult",
    "Scenario",
    "SensorEvent",
    "Vote",
    "__version__",
]
