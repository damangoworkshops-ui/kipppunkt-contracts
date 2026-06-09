"""Vertrags-Tests: Instanziierung, Validierung, Grenzen, Schema-Export."""

from __future__ import annotations

import pathlib

import pytest
from pydantic import ValidationError

from kipppunkt_contracts import (
    Choice,
    DisplayFrame,
    Effect,
    Mechanism,
    ProtectionState,
    Scenario,
    SessionPhase,
    Vote,
)
from kipppunkt_contracts.schemas import MODELS, export


def test_mechanism_keys_complete() -> None:
    # Die 10 kanonischen Keys müssen exakt vorhanden sein.
    assert {m.value for m in Mechanism} == {
        "scapegoating",
        "conformity",
        "status_promise",
        "disinformation",
        "legal_erosion",
        "responsibility_diffusion",
        "media_mechanics",
        "institutional_erosion",
        "opportunism",
        "solidarity",
    }


def test_scenario_roundtrip() -> None:
    s = Scenario(
        id="SCN-KONF-001",
        title="Alle lachen mit",
        mechanisms=[Mechanism.CONFORMITY, Mechanism.SCAPEGOATING],
        age_profiles=[],
        today_prompt="In einer Gruppe wird jemand lächerlich gemacht.",
        choices=[
            Choice(id="ask", label="nachfragen", effect=Effect(dignity=1, trust=1), prosocial=True),
            Choice(id="ignore", label="wegsehen", effect=Effect(agency=-1)),
        ],
    )
    assert s.model_validate(s.model_dump()) == s
    assert any(c.prosocial for c in s.choices)


def test_protection_state_bounds() -> None:
    assert ProtectionState().health() == 0.7
    with pytest.raises(ValidationError):
        ProtectionState(dignity=1.5)


def test_vote_requires_token() -> None:
    with pytest.raises(ValidationError):
        Vote(scenario_id="x", choice_id="a", predicted_majority_choice_id="b")  # type: ignore[call-arg]


def test_display_frame_minimal() -> None:
    f = DisplayFrame(phase=SessionPhase.DECISION, scene="threshold", protection=ProtectionState())
    assert f.phase is SessionPhase.DECISION
    assert f.participants is None  # nur in DECISION-Live-Frames gesetzt, sonst None


def test_display_frame_participants_count_only() -> None:
    # Beteiligungszahl ist additiv, >= 0 und reist verlustfrei durch JSON.
    f = DisplayFrame(phase=SessionPhase.DECISION, scene="d", protection=ProtectionState(), participants=7)
    assert f.participants == 7
    assert DisplayFrame.model_validate_json(f.model_dump_json()).participants == 7
    with pytest.raises(ValidationError):
        DisplayFrame(phase=SessionPhase.DECISION, scene="d", protection=ProtectionState(), participants=-1)


def test_display_frame_seconds_remaining() -> None:
    # Voting-Timer-Restzeit: additiv, >= 0, default None, JSON-stabil.
    assert DisplayFrame(phase=SessionPhase.DECISION, scene="d", protection=ProtectionState()).seconds_remaining is None
    f = DisplayFrame(phase=SessionPhase.DECISION, scene="d", protection=ProtectionState(), seconds_remaining=42)
    assert DisplayFrame.model_validate_json(f.model_dump_json()).seconds_remaining == 42
    with pytest.raises(ValidationError):
        DisplayFrame(phase=SessionPhase.DECISION, scene="d", protection=ProtectionState(), seconds_remaining=-1)


def test_partner_rejects_unsafe_url() -> None:
    from kipppunkt_contracts import Partner

    with pytest.raises(ValidationError):
        Partner(
            partner_id="X",
            name="Böse",
            category="c",
            region="*",
            contact_url="javascript:alert(1)",
            action_type="a",
        )
    # http/https werden akzeptiert
    Partner(
        partner_id="X",
        name="Ok",
        category="c",
        region="*",
        contact_url="https://example.org/ok",
        action_type="a",
    )


def test_schema_export(tmp_path: pathlib.Path) -> None:
    written = export(tmp_path)
    assert len(written) == len(MODELS)
    for p in written:
        assert p.exists() and p.read_text(encoding="utf-8").startswith("{")
