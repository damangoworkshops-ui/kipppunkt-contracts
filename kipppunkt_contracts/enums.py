"""Kanonische Enums — der geteilte Wortschatz der Verträge (Semantic Anchors).

Diese Werte sind die strukturelle Sicherheitsgrenze: Wo immer KI oder Clients
Werte liefern, dürfen es NUR diese sein. Siehe docs/anchors/GLOSSAR.md.
"""

from __future__ import annotations

from enum import StrEnum


class Mechanism(StrEnum):
    """Die 10 kanonischen Mechanismen-Keys (antidemokratisch + Gegen-Mechanismus)."""

    SCAPEGOATING = "scapegoating"
    CONFORMITY = "conformity"
    STATUS_PROMISE = "status_promise"
    DISINFORMATION = "disinformation"
    LEGAL_EROSION = "legal_erosion"
    RESPONSIBILITY_DIFFUSION = "responsibility_diffusion"
    MEDIA_MECHANICS = "media_mechanics"
    INSTITUTIONAL_EROSION = "institutional_erosion"
    OPPORTUNISM = "opportunism"
    SOLIDARITY = "solidarity"  # positiver Gegen-Mechanismus (Repair)


class Profile(StrEnum):
    """Zielgruppenprofile (vom Admin-Tool gesetzt)."""

    SCHOOL_12_GUIDED = "school_12_guided"
    SCHOOL_14_DEFAULT = "school_14_default"
    SCHOOL_16_ADVANCED = "school_16_advanced"
    EDUCATOR_WORKSHOP = "educator_workshop"
    ADULT_21 = "adult_21"
    MUSEUM_OPEN = "museum_open"
    EXPERT_DEMO = "expert_demo"


class SessionPhase(StrEnum):
    """Zustandsmodell einer Station-Session (Die Schwelle)."""

    ATTRACT = "attract"
    ONBOARDING = "onboarding"
    DECISION = "decision"
    AGGREGATION = "aggregation"
    THRESHOLD = "threshold"
    RESOLUTION = "resolution"
    RESET = "reset"


class FreeTextMode(StrEnum):
    OFF = "off"
    SENTENCE_BLOCKS = "sentence_blocks"
    MODERATED = "moderated"
    FREE_WORKSHOP = "free_workshop"


class Intensity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    EXPERT = "expert"


class LegalStatus(StrEnum):
    """Freigabestatus eines Inhalts — nur APPROVED darf live ausgespielt werden."""

    DRAFT = "draft"
    TO_REVIEW = "to_review"
    APPROVED = "approved"
    BLOCKED = "blocked"


class RightDisplayMode(StrEnum):
    NEUTRAL = "neutral"
    OPEN_FUTURE = "open_future"
    CLOSED_FUTURE = "closed_future"
    REPAIR = "repair"


# --- Reserviert für MVP4 (Personas/MetaHuman) ----------------------------------
class PersonaId(StrEnum):
    ANNA_HAAG = "anna_haag"
    THE_SEDUCED = "the_seduced"
    EROSION_ANALYST = "erosion_analyst"


class PersonaEmotion(StrEnum):
    REFLECTIVE = "reflective"
    SOLEMN = "solemn"
    URGENT = "urgent"
    HOPEFUL = "hopeful"


class LightingTemperature(StrEnum):
    COLD_DARK = "cold_dark"
    NEUTRAL = "neutral"
    WARM_FADE = "warm_fade"
    STROBE_FLICKER = "strobe_flicker"
