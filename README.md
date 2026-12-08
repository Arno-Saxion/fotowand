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
De Action maakt dan automatisch een nieuwe `fotos/fotos.json` en publiceert opnieuw.
Het scherm controleert elke 2 minuten op wijzigingen; inclusief de publicatie en de cache van GitHub Pages
kan het tot ongeveer 10 minuten duren voor een wijziging zichtbaar is.

Bestandsnamen: kleine letters, woorden gescheiden door `_`, bij voorkeur `.jpg`. Een staande foto (3:4) past het best.

## Aanpassen

Bovenaan het script in `index.html`:
- `VERVERS_SECONDEN`: hoe vaak er op nieuwe foto's gecontroleerd wordt
- `FOTO_VERHOUDING`: verhouding van de foto's (3/4 voor pasfoto's)
- `TUSSENVOEGSELS`: woorden die met een kleine letter blijven

## Lokaal testen

```bash
python3 scripts/maak_lijst.py
python3 -m http.server
```
en open http://localhost:8000.
