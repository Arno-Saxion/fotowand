#!/usr/bin/env python3
"""Bouwt de site in de map _site/:
- kopieert index.html en het logo
- maakt van elke foto in fotos/ verkleinde versies (320, 640 en 1280 px breed)
- schrijft _site/fotos/fotos.json met de lijst van foto's
- zet contacten.csv om naar _site/contacten.json

De originele (grote) foto's worden NIET gepubliceerd.

Draait automatisch in de GitHub Action, maar kan ook lokaal (pip install pillow):
    python3 scripts/bouw_site.py
    python3 -m http.server -d _site
"""
import csv
import json
import re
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

# Contactgegevens: contacten.csv met kolommen bestand;afkorting;telefoon;email
# (scheidingsteken ; of , — Excel mag hem gewoon opslaan als CSV)
contacten = {}
csv_pad = ROOT / "contacten.csv"
if csv_pad.exists():
    tekst = csv_pad.read_text(encoding="utf-8-sig")
    scheiding = ";" if tekst.splitlines()[0].count(";") >= tekst.splitlines()[0].count(",") else ","
    for rij in csv.DictReader(tekst.splitlines(), delimiter=scheiding):
        rij = {(k or "").strip().lower(): (v or "").strip() for k, v in rij.items()}
        bestand = rij.get("bestand", "")
        if not bestand:
            continue
        sleutel = Path(bestand).stem.lower() if "." in bestand else bestand.lower()
        afkorting = rij.get("afkorting", "").upper()
        if afkorting and not re.fullmatch(r"[A-Z]{3}\d{2}", afkorting):
            print(f"Let op: afkorting '{afkorting}' van {sleutel} is niet 3 letters + 2 cijfers")
        contacten[sleutel] = {"afkorting": afkorting,
                              "telefoon": rij.get("telefoon", ""), "email": rij.get("email", "")}
    fotonamen = {Path(f).stem.lower() for f in lijst}
    for ontbreekt in sorted(fotonamen - contacten.keys()):
        print(f"Let op: geen contactgegevens voor {ontbreekt}")
(DOEL / "contacten.json").write_text(
    json.dumps(contacten, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"{len(contacten)} contacten verwerkt")
