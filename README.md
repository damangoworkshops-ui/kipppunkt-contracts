# kipppunkt-contracts

**Der einzige geteilte Code zwischen Tier 1 (`exhibition`) und Tier 2 (`classroom`).**

Enthält die kanonischen Pydantic-Modelle + Enums (Semantic Anchors) und erzeugt
daraus sprachneutrale JSON-Schemas für Nicht-Python-Clients.

## Sicherheitsrolle
Dies ist die **Vertrags-/Sicherheitsgrenze** der Zwei-Tier-Architektur. Tier 1 und
Tier 2 teilen *keinen* Laufzeitcode — nur diese versionierten Verträge. Breaking
Changes ⇒ MAJOR-Bump + ADR im WORKLOG.

## Nutzung
```bash
pip install -e .[dev]
pytest                                  # Verträge testen
python -m kipppunkt_contracts.schemas   # JSON-Schemas nach schemas/ exportieren
```

## Inhalt
- `enums.py` — Mechanism-Keys, Profile, SessionPhase, LegalStatus …
- `models.py` — Scenario, Program, Partner, ProtectionState, Vote, RevealResult, DisplayFrame, PersonaPayload (MVP4)
- `schemas.py` — JSON-Schema-Export

Begriffe siehe `../docs/anchors/GLOSSAR.md`.
