# Fotowand collega's

Toont alle foto's uit de map `fotos/` in een raster op een (staand) scherm, met de naam eronder.
`pietje_puk.jpg` wordt **Pietje Puk**, `jan_van_der_berg.jpg` wordt **Jan van der Berg**.

## Eenmalig opzetten

1. Maak op GitHub een nieuw repository aan (bijv. `fotowand`).
2. Upload de inhoud van deze map (inclusief de verborgen map `.github`), of via de terminal:
   ```bash
   git init -b main
   git add .
   git commit -m "Fotowand"
   git remote add origin https://github.com/<gebruiker>/fotowand.git
   git push -u origin main
   ```
3. Ga in het repository naar **Settings → Pages** en kies bij *Source*: **GitHub Actions**.
4. Ga naar de tab **Actions** en start *Fotowand publiceren* één keer handmatig (of push iets).
5. De wand staat daarna op `https://<gebruiker>.github.io/fotowand/`. Open die op het scherm, fullscreen (F11 of kioskmodus).

## Foto's toevoegen of weghalen

Zet een foto in `fotos/` of verwijder er een (via de website van GitHub of met git) en commit.
De Action maakt dan automatisch verkleinde versies (320, 640 en 1280 px breed) en een nieuwe fotolijst, en publiceert opnieuw.
De originele grote foto's blijven in het repository maar worden niet gepubliceerd; de browser laadt de kleinste versie die scherp genoeg is voor het scherm.
Het scherm controleert elke 2 minuten op wijzigingen; inclusief de publicatie en de cache van GitHub Pages
kan het tot ongeveer 10 minuten duren voor een wijziging zichtbaar is.

Bestandsnamen: kleine letters, woorden gescheiden door `_`, bij voorkeur `.jpg`. Een staande foto (3:4) past het best.

## Logo

Zet het officiële logo als `logo.png` (of `logo.svg`, pas dan `index.html` aan) in de hoofdmap. Zonder logo blijft de plek leeg.

## Contactgegevens (telefoonweergave)

Op een telefoon kun je op een foto tikken: de kaart draait om en toont docentafkorting, telefoonnummer en e-mailadres
(aantikken om te bellen of mailen). Op het grote scherm draait er niets om.

De gegevens staan in `contacten.csv` (kan in Excel, opslaan als CSV):

```
bestand;afkorting;telefoon;email
pietje_puk;PUK01;06 12345678;p.puk@saxion.nl
```

`bestand` is de naam van de foto, met of zonder `.jpg`. De afkorting is 3 letters + 2 cijfers; de Action waarschuwt in zijn log als een afkorting daar niet aan voldoet. Ontbreekt iemand, dan staat op de achterkant
"Geen contactgegevens". Let op: dit bestand en de gegevens op de site zijn openbaar.

## Aanpassen

Bovenaan het script in `index.html`:
- `VERVERS_SECONDEN`: hoe vaak er op nieuwe foto's gecontroleerd wordt
- `FOTO_VERHOUDING`: verhouding van de foto's (3/4 voor pasfoto's)
- `MOBIEL_TOT`: schermbreedte waaronder de telefoonweergave geldt
- `TUSSENVOEGSELS`: woorden die met een kleine letter blijven

Kleuren en lettergrootte van de header staan bovenaan in de `<style>`.

## Lokaal testen

```bash
pip install pillow
python3 scripts/bouw_site.py
python3 -m http.server -d _site
```
en open http://localhost:8000.
