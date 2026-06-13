"""Pydantic-Verträge — der EINZIGE geteilte Code zwischen den Projekten.

Tier 1 (exhibition) und Tier 2 (classroom) hängen nur hiervon ab. Aus diesen
Modellen werden sprachneutrale JSON-Schemas erzeugt (siehe schemas.py), damit
auch Nicht-Python-Clients (Web-Frontend/TS) denselben Vertrag nutzen.
"""

from __future__ import annotations

from pydantic import AnyHttpUrl, BaseModel, Field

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

# ---------------------------------------------------------------------------
# Inhalts-Datenmodelle (Admin-Tool / Content)
# ---------------------------------------------------------------------------


class Effect(BaseModel):
    """Wirkung einer Wahl auf den Schutzraum (ganzzahlige Deltas)."""

    dignity: int = 0
    trust: int = 0
    agency: int = 0


class Choice(BaseModel):
    id: str
    label: str
    effect: Effect = Field(default_factory=Effect)
    prosocial: bool = Field(
        default=False,
        description="Zählt diese Wahl als zivilcouragiert/prosozial (für den Reveal).",
    )


class Scenario(BaseModel):
    id: str
    title: str
    mechanisms: list[Mechanism]
    age_profiles: list[Profile]
    today_prompt: str
    choices: list[Choice]
    duration_seconds: int = 90
    intensity: Intensity = Intensity.MEDIUM
    trigger_level: int = Field(0, ge=0, le=3)
    stanton_level: int = Field(0, ge=0, le=10)
    prediction_question: str = "Was glaubst du, was die meisten tun?"
    historical_sources: list[str] = Field(default_factory=list)
    curator_note: str = "Mustervergleich, keine Gleichsetzung."
    legal_status: LegalStatus = LegalStatus.TO_REVIEW
    free_text_allowed: bool = False


class Program(BaseModel):
    program_id: str
    name: str
    profile: Profile
    duration_minutes: int = 12
    modules: list[str] = Field(default_factory=list)
    scenario_ids: list[str] = Field(default_factory=list)
    free_text_mode: FreeTextMode = FreeTextMode.OFF
    trigger_level_max: int = Field(1, ge=0, le=3)
    today_mode: str = "abstract_daily_life"
    booster_enabled: bool = True
    evaluation_enabled: bool = True


class Partner(BaseModel):
    partner_id: str
    name: str
    category: str
    region: str
    contact_url: AnyHttpUrl  # nur http/https — verhindert javascript:/data: (Audit XSS)
    action_type: str
    age_fit: list[Profile] = Field(default_factory=list)
    verification_status: str = "to_review"
    last_checked: str | None = None


# ---------------------------------------------------------------------------
# Laufzeit-Zustand & Reveal
# ---------------------------------------------------------------------------


class ProtectionState(BaseModel):
    """Der demokratische Schutzraum — Werte in [0, 1]."""

    dignity: float = Field(0.7, ge=0.0, le=1.0)
    trust: float = Field(0.7, ge=0.0, le=1.0)
    agency: float = Field(0.7, ge=0.0, le=1.0)

    def health(self) -> float:
        return round((self.dignity + self.trust + self.agency) / 3.0, 4)


class Vote(BaseModel):
    """Eine anonyme Stimme: eigene Wahl + Schätzung der Mehrheit."""

    scenario_id: str
    choice_id: str
    predicted_majority_choice_id: str
    session_token: str = Field(..., description="Kurzlebiges Token; KEINE Identität.")


class RevealResult(BaseModel):
    """Reveal der pluralistischen Ignoranz — echte Zahlen, nie inszeniert."""

    scenario_id: str
    n: int
    min_n: int = 5
    below_min_n: bool = False
    predicted_prosocial_share: float = Field(0.0, ge=0.0, le=1.0)
    actual_prosocial_share: float = Field(0.0, ge=0.0, le=1.0)
    gap: float = 0.0
    note: str = ""
    sessions: int = Field(
        default=1,
        ge=1,
        description=(
            "Anzahl Sessions, die in diesen Reveal eingeflossen sind. "
            "1 = nur die aktuelle Session (kein Backstop). "
            "> 1 = historische Sessions wurden via Aggregat-Backstop eingeblendet."
        ),
    )


# ---------------------------------------------------------------------------
# Events & Display-Frames (Schnittstellen)
# ---------------------------------------------------------------------------


class SensorEvent(BaseModel):
    """Sensor/Voting -> Orchestrator."""

    type: str  # presence | timeline_scrub | gesture | vote | ...
    payload: dict = Field(default_factory=dict)


class DisplayFrame(BaseModel):
    """Orchestrator -> Visualisierung (Web/UE5). Der MVP1-Ausgabevertrag."""

    phase: SessionPhase
    scene: str
    protection: ProtectionState
    mechanism: Mechanism | None = None
    reveal: RevealResult | None = None
    left_source_id: str | None = None
    right_mode: RightDisplayMode = RightDisplayMode.NEUTRAL
    actions: list[str] = Field(default_factory=list)
    audio_cue: str = "ambient"
    caption: str = Field("", description="Untertitel/Barrierefreiheit.")
    participants: int | None = Field(
        default=None,
        ge=0,
        description=(
            "Live-Beteiligungszahl der aktuellen Entscheidung (nur in der DECISION-Phase gesetzt). "
            "Bewusst NUR die Anzahl, NIE die Verteilung — die bleibt bis zum Reveal verborgen "
            "(Schutz der pluralistischen Ignoranz)."
        ),
    )
    seconds_remaining: int | None = Field(
        default=None,
        ge=0,
        description=(
            "Verbleibende Sekunden der aktuellen Entscheidungsphase (nur gesetzt, wenn ein "
            "Voting-Timer konfiguriert ist und die Phase DECISION ist). Server-berechnet beim "
            "Frame-Bau; der Client zählt lokal herunter und resynchronisiert mit jedem Frame."
        ),
    )
    stanton_level: int = Field(
        0,
        ge=0,
        le=10,
        description=(
            "Stanton-Skala-Stufe des aktuellen Szenarios (1–10). 0 = kein Auto-Highlight. "
            "Nur in der AGGREGATION-Phase gesetzt."
        ),
    )


# ---------------------------------------------------------------------------
# Persona-Vertrag — reserviert für MVP4 (MetaHuman/TTS); hier nur definiert.
# ---------------------------------------------------------------------------


class PersonaPayload(BaseModel):
    spoken_text: str = Field(..., max_length=600)
    persona: PersonaId
    emotion: PersonaEmotion
    lighting: LightingTemperature
    ui_friction: float = Field(..., ge=0.0, le=1.0)
    detected_mechanism: Mechanism
