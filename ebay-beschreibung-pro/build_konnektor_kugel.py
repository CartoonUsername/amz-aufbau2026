# Kompakte Version: Wichtiger Hinweis unverändert, alles andere auf das Nötigste gekürzt.
import html
F = "font-family:Arial,Helvetica,sans-serif;"
INK, MUTED, NAVY, SOFT, LINE = "#222222", "#667180", "#1f3a5f", "#eef1f4", "#d5dbe1"

def wrap(x):
    return f'<div style="{F}color:{INK};font-size:14px;line-height:1.5;max-width:800px;margin:0 auto;padding:0 8px;">{x}</div>'

def title(t, sub, facts):
    return (f'<div style="font-size:22px;line-height:1.25;font-weight:bold;color:{NAVY};margin:0 0 3px;">{t}</div>'
            f'<div style="font-size:15px;margin:0 0 4px;">{sub}</div>'
            f'<div style="font-size:12.5px;color:{MUTED};margin:0 0 10px;padding-bottom:8px;border-bottom:2px solid {NAVY};">{facts}</div>')

def notice(label, text):
    return (f'<div style="background:#fafafa;border:1px solid {LINE};padding:9px 12px;font-size:12.5px;color:{MUTED};margin:0 0 12px;">'
            f'<b style="color:{INK};">{label}</b> {text}</div>')

def table(headers, rows):
    th = "".join(f'<td style="background:{NAVY};color:#fff;font-size:12px;font-weight:bold;padding:5px 10px;">{h}</td>' for h in headers)
    body = ""
    for i, row in enumerate(rows):
        bg = "#ffffff" if i % 2 == 0 else "#f7f8fa"
        cells = ""
        for j, c in enumerate(row):
            extra = f"font-weight:bold;color:{NAVY};" if j == 0 else ""
            cells += f'<td style="background:{bg};padding:6px 10px;border-bottom:1px solid {LINE};{extra}">{c}</td>'
        body += f"<tr>{cells}</tr>"
    return f'<table style="width:100%;border-collapse:collapse;border:1px solid {LINE};margin:0 0 8px;"><tr>{th}</tr>{body}</table>'

def kv(rows):
    body = ""
    for i, (a, b) in enumerate(rows):
        bg = "#ffffff" if i % 2 == 0 else "#f7f8fa"
        body += (f'<tr><td style="background:{bg};padding:5px 10px;border-bottom:1px solid {LINE};color:{MUTED};width:45%;">{a}</td>'
                 f'<td style="background:{bg};padding:5px 10px;border-bottom:1px solid {LINE};font-weight:bold;">{b}</td></tr>')
    return f'<table style="width:100%;border-collapse:collapse;border:1px solid {LINE};margin:0 0 8px;">{body}</table>'

def p(t, size="14px", color=INK, mb="6px"):
    return f'<div style="font-size:{size};color:{color};margin:0 0 {mb};">{t}</div>'

def foot(t):
    return f'<div style="font-size:11.5px;color:{MUTED};margin:12px 0 0;padding-top:8px;border-top:1px solid {LINE};">{t}</div>'

def bar(t):
    return (f'<div style="{F}max-width:800px;margin:0 auto 10px;padding:0 8px;"><div style="background:{NAVY};color:#fff;font-size:12px;'
            f'font-weight:bold;letter-spacing:2px;text-transform:uppercase;padding:5px 12px;">{t}</div></div>')


NOTE_DE = "Dieses Produkt stammt von einem Drittanbieter und ist <b>kein Original</b> von USM Haller. „USM Haller“ ist eine geschützte Marke der USM U. Schärer Söhne AG und wird hier ausschließlich genannt, um die Kompatibilität zu beschreiben. Wir sind kein Vertriebspartner von USM. Original-Teile erhältst du beim Hersteller selbst oder bei dessen autorisierten Händlern."
NOTE_EN = "This product comes from a third-party supplier and is <b>not an original</b> USM Haller part. “USM Haller” is a protected trademark of USM U. Schärer Söhne AG and is mentioned here only to describe compatibility. We are not a distributor of USM. Original parts are available from the manufacturer itself or from its authorised dealers."


# ---------- Querverweise (eigene eBay-Angebote) ----------
LINKS = {
 "konnektor": "https://www.ebay.de/itm/267863247783?var=567827373072",
 "rohre":     "https://www.ebay.de/itm/267813287283",
 "rolle":     "https://www.ebay.de/itm/267842490118",
 "platte":    "https://www.ebay.de/itm/267818749462",
}
NAMES = {
 "konnektor": ("Konnektor", "Connector"),
 "rohre":     ("Rohre", "Tubes"),
 "rolle":     ("Führungsrolle", "Guide roller"),
 "platte":    ("Tischplatte", "Table top"),
}
# Bild-Basis: Bilder müssen öffentlich per https erreichbar sein (z. B. eBay-Bilderhosting); Dateien liegen in querverweis/
import base64, os, sys
IMG_BASE = os.environ.get("IMG_BASE", "https://raw.githubusercontent.com/CartoonUsername/amz-aufbau2026/claude/sweet-hypatia-0yzrx9/ebay-beschreibung-pro/querverweis")
PREVIEW = os.environ.get("PREVIEW") == "1"
SUB = {"konnektor": ("Verbindet Rohr und Kugel", "Joins tube and ball"),
       "rohre": ("Verchromte Rohre, drei Längen", "Chrome tubes, three lengths"),
       "rolle": ("Rolle mit Metallhalterung", "Roller with metal bracket"),
       "platte": ("Beschichtete Tischplatte", "Coated table top")}

def img_src(k):
    if PREVIEW:
        return "data:image/jpeg;base64," + base64.b64encode(open(f"querverweis/{k}.jpg", "rb").read()).decode()
    return f"{IMG_BASE}/{k}.jpg"

def tiles(keys, lang):
    i = 0 if lang == "de" else 1
    cta = "Zum Angebot" if lang == "de" else "View item"
    head = "Passend dazu aus unserem Angebot" if lang == "de" else "Matching items from our shop"
    cards = ""
    for k in keys:
        name = NAMES[k][i]
        cards += (f'<div style="display:inline-block;vertical-align:top;width:47%;min-width:150px;margin:0 1% 14px;text-align:center;box-sizing:border-box;">'
                  f'<a href="{LINKS[k]}" target="_blank" style="text-decoration:none;color:{NAVY};display:block;">'
                  f'<img src="{img_src(k)}" alt="{name}" width="250" style="width:100%;max-width:250px;height:auto;border:1px solid {LINE};display:block;margin:0 auto 8px;"></a>'
                  f'<div style="font-size:15px;font-weight:bold;color:{NAVY};">{name}</div>'
                  f'<div style="font-size:12.5px;color:{MUTED};margin:0 0 8px;">{SUB[k][i]}</div>'
                  f'<a href="{LINKS[k]}" target="_blank" style="display:inline-block;background:{NAVY};color:#ffffff;font-size:13px;font-weight:bold;text-decoration:none;padding:8px 18px;border-radius:3px;">{cta} &rsaquo;</a></div>')
    return (f'<div style="font-size:16px;font-weight:bold;color:{NAVY};margin:18px 0 10px;padding-bottom:5px;border-bottom:2px solid {NAVY};">{head}</div>'
            f'<div style="text-align:center;">{cards}</div>')

def build(name, de, en):
    code = ("<!-- ===== DEUTSCH ===== -->\n" + bar("Deutsch") + "\n" + de + "\n\n<div style=\"height:18px;\"></div>\n"
            "<!-- ===== ENGLISH ===== -->\n" + bar("English") + "\n" + en + "\n")
    open(name, "w", encoding="utf-8").write(code)

# ---------- Konnektor ----------
build("beschreibung-konnektor.html",
 wrap(title("Konnektor, kompatibel mit USM Haller", "Ersatz-Verbinder zwischen Rohr und Kugel", "Neu")
  + notice("Wichtiger Hinweis:", NOTE_DE)
  + kv([("Artikel", "Konnektor (Verbinder) für Rohr und Kugel"),
        ("Funktion", "verbindet Rohr und Kugel, sitzt verdeckt im Rohrende"),
        ("Material", "Metall, mattsilber, Gewindebolzen und Kappe schwarz"),
        ("Maße", "ca. 42 mm lang, ca. 16 mm Durchmesser"),
        ("Gewinde", "M8"),
        ("Montage", "Gewindebolzen in die Kugel schrauben, Hülse ins Rohr stecken, am Innensechskant festziehen"),
        ("Zustand", "Neu")])
  + p("Bitte vergleiche Maße und Gewinde vor dem Kauf mit deinem Möbel. Eine 100-%ige Passgenauigkeit zu allen Originalteilen können wir nicht zusichern, geringe Fertigungstoleranzen sind möglich.", "12.5px", MUTED, "8px")
  + p("<b>Lieferumfang:</b> 1 Stück Konnektor. <b>Nicht enthalten:</b> Rohre, Kugeln, Werkzeug.")
  + p("<b>Größere Mengen:</b> auf Anfrage möglich. Bitte senden Sie uns dazu eine Nachricht.", "13px", "#222222", "6px")),
 wrap(title("Connector, compatible with USM Haller", "Replacement connector between tube and ball", "New")
  + notice("Important notice:", NOTE_EN)
  + kv([("Item", "Connector for tube and ball"),
        ("Function", "joins tube and ball, sits hidden inside the tube end"),
        ("Material", "Metal, matt silver, threaded stud and cap black"),
        ("Dimensions", "ca. 42 mm long, ca. 16 mm diameter"),
        ("Thread", "M8"),
        ("Assembly", "Screw the threaded stud into the ball, slide the sleeve into the tube, tighten at the hex socket"),
        ("Condition", "New")])
  + p("Please compare dimensions and thread with your furniture before purchase. We cannot guarantee a 100% fit with all original parts; minor manufacturing tolerances are possible.", "12.5px", MUTED, "8px")
  + p("<b>Included:</b> 1 connector. <b>Not included:</b> tubes, balls, tools.")
  + p("<b>Larger quantities:</b> available on request. Please send us a message.", "13px", "#222222", "6px")))

# ---------- Kugel ----------
build("beschreibung-kugel.html",
 wrap(title("Kugel, kompatibel mit USM Haller", "Ersatz-Kugel zum Verbinden von Rohren", "Neu")
  + notice("Wichtiger Hinweis:", NOTE_DE)
  + kv([("Artikel", "Kugel (Eckverbinder) für Rohre"),
        ("Funktion", "verbindet mehrere Rohre über Konnektoren in alle Raumrichtungen"),
        ("Material", "Metall, verchromt"),
        ("Oberfläche", "hochglänzend"),
        ("Durchmesser", "ca. 25 mm"),
        ("Gewindebohrungen", "M8, auf drei Achsen angeordnet"),
        ("Menge wählbar", "1 · 10 · 20 · 30 Stück"),
        ("Zustand", "Neu")])
  + p("Bitte vergleiche Durchmesser und Gewinde vor dem Kauf mit deinem Möbel. Eine 100-%ige Passgenauigkeit zu allen Originalteilen können wir nicht zusichern, geringe Fertigungstoleranzen sind möglich.", "12.5px", MUTED, "8px")
  + p("<b>Lieferumfang:</b> Kugel(n) in der gewählten Menge. <b>Nicht enthalten:</b> Konnektoren, Rohre, Werkzeug.")
  + p("<b>Größere Mengen:</b> auf Anfrage möglich. Bitte senden Sie uns dazu eine Nachricht.", "13px", "#222222", "6px")
  + tiles(["konnektor","rohre","rolle","platte"], "de")),
 wrap(title("Ball, compatible with USM Haller", "Replacement ball for joining tubes", "New")
  + notice("Important notice:", NOTE_EN)
  + kv([("Item", "Ball (corner joint) for tubes"),
        ("Function", "joins several tubes via connectors in all directions"),
        ("Material", "Metal, chrome-plated"),
        ("Finish", "high gloss"),
        ("Diameter", "ca. 25 mm"),
        ("Threaded holes", "M8, arranged on three axes"),
        ("Quantity", "1 · 10 · 20 · 30 pieces"),
        ("Condition", "New")])
  + p("Please compare diameter and thread with your furniture before purchase. We cannot guarantee a 100% fit with all original parts; minor manufacturing tolerances are possible.", "12.5px", MUTED, "8px")
  + p("<b>Included:</b> ball(s) in the selected quantity. <b>Not included:</b> connectors, tubes, tools.")
  + p("<b>Larger quantities:</b> available on request. Please send us a message.", "13px", "#222222", "6px")
  + tiles(["konnektor","rohre","rolle","platte"], "en")))
