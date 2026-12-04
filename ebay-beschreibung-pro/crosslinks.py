"""Setzt Querverweis-Kacheln (Bild + Button) in die fertigen eBay-Beschreibungen ein.
Aufruf: python3 crosslinks.py  -> schreibt *-links.html (eBay, Bilder per IMG_BASE) und vorschau-*.html (Bilder eingebettet)."""
import base64, os, re
NAVY, MUTED, LINE = "#1f3a5f", "#667180", "#d5dbe1"
IMG_BASE = os.environ.get("IMG_BASE", "https://raw.githubusercontent.com/CartoonUsername/amz-aufbau2026/claude/sweet-hypatia-0yzrx9/ebay-beschreibung-pro/querverweis")
LINKS = {
 "konnektor": "https://www.ebay.de/itm/267863247783?var=567827373072",
 "rohre":     "https://www.ebay.de/itm/267813287283",
 "rolle":     "https://www.ebay.de/itm/267842490118",
 "platte":    "https://www.ebay.de/itm/267818749462",
 "kugel":     os.environ.get("KUGEL_URL", "https://www.ebay.de/itm/267863306648"),   # nach dem Freischalten eintragen
}
NAMES = {"konnektor": ("Konnektor", "Connector"), "rohre": ("Rohre", "Tubes"),
         "rolle": ("Führungsrolle", "Guide roller"), "platte": ("Tischplatte", "Table top"),
         "kugel": ("Kugel", "Ball")}
SUB = {"konnektor": ("Verbindet Rohr und Kugel", "Joins tube and ball"),
       "rohre": ("Verchromte Rohre, drei Längen", "Chrome tubes, three lengths"),
       "rolle": ("Rolle mit Metallhalterung", "Roller with metal bracket"),
       "platte": ("Beschichtete Tischplatte", "Coated table top"),
       "kugel": ("Verchromte Verbindungskugel", "Chrome connection ball")}
FILES = {"konnektor": "beschreibung-konnektor.html", "rohre": "beschreibung-klein-82.html",
         "rolle": "beschreibung-rolle.html", "platte": "beschreibung-platte.html"}

def src(k, preview):
    if preview:
        return "data:image/jpeg;base64," + base64.b64encode(open(f"querverweis/{k}.jpg", "rb").read()).decode()
    return f"{IMG_BASE}/{k}.jpg"

def tiles(keys, lang, preview):
    i = 0 if lang == "de" else 1
    cta = "Zum Angebot" if lang == "de" else "View item"
    head = "Passend dazu aus unserem Angebot" if lang == "de" else "Matching items from our shop"
    cards = ""
    for k in keys:
        if not LINKS[k]:
            continue
        n = NAMES[k][i]
        cards += (f'<div style="display:inline-block;vertical-align:top;width:47%;min-width:150px;margin:0 1% 14px;text-align:center;box-sizing:border-box;">'
                  f'<a href="{LINKS[k]}" target="_blank" style="text-decoration:none;color:{NAVY};display:block;">'
                  f'<img src="{src(k, preview)}" alt="{n}" width="250" style="width:100%;max-width:250px;height:auto;border:1px solid {LINE};display:block;margin:0 auto 8px;"></a>'
                  f'<div style="font-size:15px;font-weight:bold;color:{NAVY};">{n}</div>'
                  f'<div style="font-size:12.5px;color:{MUTED};margin:0 0 8px;">{SUB[k][i]}</div>'
                  f'<a href="{LINKS[k]}" target="_blank" style="display:inline-block;background:{NAVY};color:#ffffff;font-size:13px;font-weight:bold;text-decoration:none;padding:8px 18px;border-radius:3px;">{cta} &rsaquo;</a></div>')
    return (f'<div style="font-size:16px;font-weight:bold;color:{NAVY};margin:18px 0 10px;padding-bottom:5px;border-bottom:2px solid {NAVY};">{head}</div>'
            f'<div style="text-align:center;">{cards}</div>')

def inject(html, me, preview):
    others = [k for k in NAMES if k != me]
    marker = '\n\n<div style="height:18px;"></div>'
    a, b = html.split(marker)
    a = a.rstrip()
    assert a.endswith("</div>")
    a = a[:-6] + tiles(others, "de", preview) + "</div>"
    b = b.rstrip()
    assert b.endswith("</div>")
    b = b[:-6] + tiles(others, "en", preview) + "</div>\n"
    return a + marker + b

for me, f in FILES.items():
    html = open(f, encoding="utf-8").read()
    base = me
    open(f"beschreibung-{base}-links.html", "w", encoding="utf-8").write(inject(html, me, False))
    open(f"vorschau-{base}.html", "w", encoding="utf-8").write(inject(html, me, True))
    print(me, os.path.getsize(f"beschreibung-{base}-links.html"))
