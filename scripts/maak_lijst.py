#!/usr/bin/env python3
"""Maakt fotos/fotos.json: een lijst van alle foto's in de map fotos/.

Draait automatisch in de GitHub Action, maar kan ook lokaal:
    python3 scripts/maak_lijst.py
"""
import json
from pathlib import Path

MAP = Path(__file__).resolve().parent.parent / "fotos"
EXTENSIES = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

bestanden = sorted(
    (p.name for p in MAP.iterdir() if p.is_file() and p.suffix.lower() in EXTENSIES),
    key=str.lower,
)

(MAP / "fotos.json").write_text(json.dumps(bestanden, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"{len(bestanden)} foto's gevonden")
