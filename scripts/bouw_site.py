#!/usr/bin/env python3
"""Bouwt de site in de map _site/:
- kopieert index.html en het logo
- maakt van elke foto in fotos/ verkleinde versies (320, 640 en 1280 px breed)
- schrijft _site/fotos/fotos.json met de lijst van foto's

De originele (grote) foto's worden NIET gepubliceerd.

Draait automatisch in de GitHub Action, maar kan ook lokaal (pip install pillow):
    python3 scripts/bouw_site.py
    python3 -m http.server -d _site
"""
import json
import shutil
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
BRON = ROOT / "fotos"
DOEL = ROOT / "_site"
BREEDTES = [320, 640, 1280]
EXTENSIES = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".heic"}
KWALITEIT = 82

if DOEL.exists():
    shutil.rmtree(DOEL)
DOEL.mkdir()

# Vaste bestanden kopiëren
for naam in ["index.html", "logo.png", "logo.svg"]:
    if (ROOT / naam).exists():
        shutil.copy2(ROOT / naam, DOEL / naam)

for b in BREEDTES:
    (DOEL / "fotos" / str(b)).mkdir(parents=True)

lijst = []
bestanden = sorted(
    (p for p in BRON.iterdir() if p.is_file() and p.suffix.lower() in EXTENSIES),
    key=lambda p: p.name.lower(),
) if BRON.exists() else []

for pad in bestanden:
    try:
        with Image.open(pad) as im:
            im = ImageOps.exif_transpose(im)  # telefoonfoto's rechtop zetten
            im = im.convert("RGB")
            uit = pad.stem + ".jpg"
            for b in BREEDTES:
                kopie = im.copy()
                if kopie.width > b:
                    kopie.thumbnail((b, b * 10), Image.LANCZOS)
                kopie.save(DOEL / "fotos" / str(b) / uit, "JPEG",
                           quality=KWALITEIT, optimize=True, progressive=True)
            lijst.append(uit)
    except Exception as e:
        print(f"Overgeslagen: {pad.name} ({e})")

(DOEL / "fotos" / "fotos.json").write_text(
    json.dumps(lijst, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"{len(lijst)} foto's verwerkt in {len(BREEDTES)} formaten")
