# plentyONE Artikel-UI Helper

Tampermonkey-Userscript, das die neue plentyONE Artikel-UI v3 komfortabler macht (kein offizielles Plugin, nur Anzeige/Navigation, schreibt nichts).

## Funktionen
- Kompaktansicht (kleinere Zeilen/Felder/Tabs), im Tampermonkey-Menü ein-/ausschaltbar
- Buttons „Übersicht", „Schließen", „Hauptartikel"
- Varianten-Navigation ◀ ▶ mit Position (z. B. 3/12) über die REST-API (nur GET)
- Variantenbild als Vorschau

## Installation
1. Tampermonkey in Chrome/Firefox installieren.
2. `plentyone-item-helper.user.js` öffnen/als neues Script einfügen.
3. `@match` auf deine System-URL anpassen, plentyONE neu laden.

## Status
Ungetestet gegen die echte Oberfläche: CSS-Selektoren, Token-Key (`localStorage`) und REST-Pfade stehen in `CONFIG` und müssen beim ersten Test ggf. korrigiert werden (Konsole: Meldungen mit `[PIH]`).

## Geplant
Massenbearbeitung (Tabelle/CSV), Bilderverwaltung (Sortierung nach unten, Austausch), Eigenschaften-Schnellpflege.
