"""Export der Verträge als sprachneutrale JSON-Schemas.

So können Nicht-Python-Clients (Web/TS, später UE5) exakt denselben Vertrag
konsumieren. Aufruf: ``python -m kipppunkt_contracts.schemas``.
"""

from __future__ import annotations

import json
import pathlib

from .models import (
    DisplayFrame,
    Partner,
    PersonaPayload,
    Program,
    ProtectionState,
    RevealResult,
    Scenario,
    SensorEvent,
    Vote,
)

MODELS = {
    "scenario": Scenario,
    "program": Program,
    "partner": Partner,
    "protection_state": ProtectionState,
    "vote": Vote,
    "reveal_result": RevealResult,
    "sensor_event": SensorEvent,
    "display_frame": DisplayFrame,
    "persona_payload": PersonaPayload,
}


def export(out_dir: pathlib.Path | str = "schemas") -> list[pathlib.Path]:
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    written: list[pathlib.Path] = []
    for name, model in MODELS.items():
        path = out / f"{name}.schema.json"
        path.write_text(
            json.dumps(model.model_json_schema(), indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        written.append(path)
    return written


if __name__ == "__main__":  # pragma: no cover
    here = pathlib.Path(__file__).resolve().parent.parent / "schemas"
    paths = export(here)
    print(f"{len(paths)} Schemas geschrieben nach {here}")
