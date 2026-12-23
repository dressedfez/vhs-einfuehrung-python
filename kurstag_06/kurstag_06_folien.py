# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo",
#     "pandas==2.3.3",
#     "openpyxl==3.1.5",
# ]
# ///

# Zellenausdrücke und Rückgaben gehören zum marimo-Notebook-Format.
# ruff: noqa: B018, PLR1711, UP003

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    width="medium",
    layout_file="layouts/kurstag_06_folien.slides.json",
    css_file="layouts/folien.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    import pprint as _pprint

    import pandas as pd

    def _ausgabe(ergebnis):
        """DataFrames als Tabelle, alles andere als Text anzeigen."""
        if isinstance(ergebnis, pd.DataFrame):
            tabelle = ergebnis.to_html(border=0)
            return mo.Html(
                "<style>.vhs-tabelle table{border-collapse:collapse;font-size:.95rem}"
                ".vhs-tabelle th,.vhs-tabelle td{padding:.25rem .8rem;text-align:right;"
                "border-bottom:1px solid #d7e3ef}.vhs-tabelle th{color:#082f5b;background:#f0f5fb}"
                f"</style><div class='vhs-tabelle'>{tabelle}</div>"
            )
        text = ergebnis if isinstance(ergebnis, str) else _pprint.pformat(
            ergebnis, width=88, compact=True, sort_dicts=False
        )
        return mo.md(f"```text\n{text}\n```")

    def _code_und_ergebnis(erklaerung, code, ergebnis):
        return [
            mo.md(
                f"{erklaerung}\n\n**Python-Code**\n\n"
                f"```python\n{code}\n```\n\n**Ergebnis**"
            ),
            _ausgabe(ergebnis),
        ]

    def beispiel(titel, erklaerung, code, ergebnis, nebeneinander=False):
        """Mit nebeneinander=True steht das Ergebnis rechts, für lange Ausgaben."""
        if nebeneinander:
            return mo.vstack([
                mo.md(f"## {titel}\n\n{erklaerung}"),
                mo.hstack(
                    [
                        mo.md(f"**Python-Code**\n\n```python\n{code}\n```"),
                        mo.vstack([mo.md("**Ergebnis**"), _ausgabe(ergebnis)]),
                    ],
                    widths="equal",
                    gap=2,
                ),
            ])
        return mo.vstack(
            [mo.md(f"## {titel}"), *_code_und_ergebnis(erklaerung, code, ergebnis)]
        )

    def uebung_kopf(nummer, titel, art="uebung", gesamt=4):
        """Farbiger Kopf mit Linien, damit Übungen und Lösungen sofort auffallen."""
        farbe, hintergrund = ("#237a3b", "#eef8f0") if art == "loesung" else ("#ed6a32", "#fff4ec")
        marke = {
            "uebung": f"Übung {nummer} von {gesamt}",
            "jetzt": f"Jetzt Übung {nummer} von {gesamt} · im Arbeitsheft",
            "loesung": f"Lösung · Übung {nummer}",
        }[art]
        return mo.Html(
            f'<div style="border-top:6px solid {farbe};border-bottom:2px solid {farbe};'
            f'background:{hintergrund};padding:.9rem 1.2rem;margin:0 0 .8rem;text-align:left">'
            f'<span style="display:inline-block;background:{farbe};color:#fff;font-weight:800;'
            f'font-size:1.05rem;letter-spacing:.12em;text-transform:uppercase;padding:.15rem .6rem;'
            f'border-radius:4px">{marke}</span>'
            f'<div style="margin:.35rem 0 0;color:#082f5b;font-size:2.3rem;font-weight:700;'
            f'line-height:1.2">{titel}</div></div>'
        )

    def loesung(nummer, titel, erklaerung, code, ergebnis):
        return mo.vstack([
            uebung_kopf(nummer, titel, "loesung"),
            *_code_und_ergebnis(erklaerung, code, ergebnis),
        ])
    return beispiel, loesung, pd, uebung_kopf


@app.cell(hide_code=True)
def _(mo):
    from base64 import b64encode as _b64encode

    _logo_data = _b64encode(
        (mo.notebook_dir() / "public/vhs-dresden-logo.png").read_bytes()
    ).decode("ascii")
    _cover_html = """
    <style>
      .vhs-kursstart { box-sizing: border-box; display: block; min-height: 440px; padding: 2.2rem 2.5rem; overflow: hidden; position: relative; border: 1px solid #d7e3ef; border-left: 10px solid #082f5b; border-radius: 24px; background: radial-gradient(circle at 92% 8%, rgba(255, 184, 40, .22) 0 15%, transparent 15.5%), linear-gradient(125deg, #fbfdff 0%, #f0f5fb 58%, #e4eef7 100%); color: #102f51; font-family: system-ui, sans-serif; }
      .vhs-kursstart-copy { position: relative; z-index: 1; max-width: calc(100% - 270px); }
      .vhs-kursstart-logo { display: inline-block; margin-bottom: 1.5rem; padding: .5rem .8rem; border-radius: 12px; background: #fff; box-shadow: 0 6px 20px rgba(7, 40, 74, .08); }
      .vhs-kursstart-logo img { display: block; width: min(290px, 62vw); height: auto; }
      .vhs-kursstart-series { margin: 0 0 .4rem; color: #147e9e; font-size: .86rem; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; }
      .vhs-kursstart-title { margin: 0; color: #082f5b; font-size: clamp(2.1rem, 4.3vw, 3.6rem); font-weight: 800; line-height: 1.05; }
      .vhs-kursstart-title span { display: block; margin-top: .25rem; color: #17668e; font-size: .68em; }
      .vhs-kursstart-summary { max-width: 39rem; margin: 1rem 0 1.25rem; color: #38526d; font-size: 1.08rem; line-height: 1.5; }
      .vhs-kursstart-motto { display: inline-block; padding: .55rem .85rem; border: 1px solid #cfdeeb; border-radius: 999px; background: rgba(255,255,255,.78); color: #173a5d; font-size: .9rem; font-weight: 650; }
      .vhs-kursstart-motto b { padding: 0 .35rem; color: #ed6a32; }
      .vhs-kursstart-art { position: absolute; top: 50%; right: 4%; transform: translateY(-50%); display: grid; place-items: center; width: 220px; height: 220px; border: 1px solid rgba(8,47,91,.12); border-radius: 50%; background: rgba(255,255,255,.48); box-shadow: inset 0 0 0 15px rgba(255,255,255,.28); }
      .vhs-kursstart-core { display: grid; place-items: center; width: 134px; height: 134px; border-radius: 50%; background: #082f5b; box-shadow: 0 16px 30px rgba(8,47,91,.2); color: white; font-size: 3rem; font-weight: 850; letter-spacing: -.08em; }
      .vhs-kursstart-dot { position: absolute; display: block; width: 34px; height: 34px; border-radius: 50%; box-shadow: 0 4px 14px rgba(8,47,91,.12); }
      .vhs-kursstart-dot.one { top: 10px; left: 91px; width: 29px; height: 29px; background: #f6b627; }
      .vhs-kursstart-dot.two { top: 72px; right: 5px; background: #e84b3c; }
      .vhs-kursstart-dot.three { right: 31px; bottom: 17px; width: 27px; height: 27px; background: #39a5d6; }
      .vhs-kursstart-dot.four { bottom: 31px; left: 12px; width: 39px; height: 39px; background: #ef6d32; }
      .vhs-kursstart-dot.five { top: 50px; left: 20px; width: 22px; height: 22px; background: #318fc0; }
      @media (max-width: 680px) { .vhs-kursstart { min-height: 390px; padding: 1.5rem; } .vhs-kursstart-copy { max-width: none; } .vhs-kursstart-art { display: none; } }
    </style>
    <section class="vhs-kursstart">
      <div class="vhs-kursstart-copy">
        <div class="vhs-kursstart-logo"><img src="data:image/png;base64,__VHS_LOGO__" alt="Volkshochschule Dresden e.V."></div>
        <p class="vhs-kursstart-series">Python für Daten und KI</p>
        <h1 class="vhs-kursstart-title">Kurstag 6<span>Pandas II · Daten auswerten</span></h1>
        <p class="vhs-kursstart-summary">Fehlende Werte behandeln, neue Spalten berechnen und Gruppen vergleichen.</p>
        <div class="vhs-kursstart-motto">Daten <b>·</b> Fragen <b>·</b> Erkenntnisse</div>
      </div>
      <div class="vhs-kursstart-art" aria-hidden="true"><div class="vhs-kursstart-core">df</div><i class="vhs-kursstart-dot one"></i><i class="vhs-kursstart-dot two"></i><i class="vhs-kursstart-dot three"></i><i class="vhs-kursstart-dot four"></i><i class="vhs-kursstart-dot five"></i></div>
    </section>
    """
    mo.Html(_cover_html.replace("__VHS_LOGO__", _logo_data))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Unser Weg heute

    Fehlende Werte erkennen und bewusst behandeln, neue Spalten berechnen und Gruppen vergleichen. Zum Schluss stellen wir Ergebnisse in einer Pivot-Tabelle gegenüber.

    **Leitfrage:** Wie unterscheidet sich der Umsatz nach Kategorie und Region?

    **Nächstes Mal in Kurstag 7:** Ergebnisse als Diagramme zeigen.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Gemeinsam am Rechner

    - Zu zweit: Eine Person tippt, die andere erklärt und prüft.
    - Nach jeder Übung die Rollen wechseln.
    - Erst überlegen, welche Zeilen und Spalten übrig bleiben, dann ausführen und vergleichen.
    - Bei einem Fehler die erste rote Zelle lesen und dort beginnen.

    **Schon Erfahrung?** Bearbeite den Zusatzteil im Arbeitsheft.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das Notebook öffnen

    Im Terminal im Ordner `kurstag_06`:

    ```sh
    uvx marimo run --sandbox kurstag_06_folien.py
    ```

    Für Live-Coding und die Folienansicht:

    ```sh
    uvx marimo edit --sandbox kurstag_06_folien.py
    ```

    `--sandbox` installiert Pandas automatisch mit. Mit den Pfeiltasten blättern. **C** öffnet den Code der aktuellen Zelle; **Shift+Enter** führt sie aus.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Kurz zurück zu Kurstag 5

    ```python
    verkauf.head()                                         # Tabelle ansehen
    verkauf[["Produkt", "Umsatz"]]                         # Spalten auswählen
    verkauf.loc[verkauf["Region"] == "Dresden"]            # Zeilen filtern
    verkauf.loc[verkauf["Umsatz"] > 500, ["Produkt"]]      # beides zusammen
    ```

    Heute verändern wir Tabellen und fassen sie zusammen.
    """)
    return


@app.cell
def _(beispiel, mo, pd):
    verkauf = pd.read_excel(mo.notebook_dir() / "online_shop_verkaufsdaten.xlsx", sheet_name="Verkaufsdaten")
    beispiel(
        "Fehlt etwas in den Verkaufsdaten?",
        "Nein: In keiner Spalte fehlt ein Wert. In der Praxis ist das selten, deshalb üben wir zuerst mit einer kleinen lückenhaften Tabelle.",
        'verkauf = pd.read_excel(\n    "online_shop_verkaufsdaten.xlsx",\n    sheet_name="Verkaufsdaten",\n)\nverkauf.isna().sum()',
        verkauf.isna().sum(),
        nebeneinander=True,
    )
    return (verkauf,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Fehlende Werte

    Pandas zeigt fehlende Werte als `NaN` oder `None`. Ein fehlender Wert heißt **unbekannt**, nicht null.

    - `isna().sum()` zählt fehlende Werte je Spalte.
    - `dropna(subset=["Menge"])` entfernt Zeilen, in denen die Menge fehlt.
    - `fillna("Unbekannt")` setzt einen Ersatzwert ein.

    Welche Behandlung passt, hängt von der Frage ab. Alle drei lassen die ursprüngliche Tabelle unverändert.
    """)
    return


@app.cell
def _(beispiel, pd):
    bestellungen = pd.DataFrame({
        "Region": ["Dresden", "Leipzig", None, "Dresden", "Leipzig"],
        "Produkt": ["Buch", "Stift", "Buch", "Stift", "Buch"],
        "Menge": [2, 3, 1, None, 2],
        "Preis": [12.0, 2.5, 12.0, 2.5, 12.0],
    })
    beispiel(
        "Fehlende Werte finden",
        "In dieser kleinen Tabelle fehlen eine Region und eine Menge.",
        "bestellungen.isna().sum()",
        bestellungen.isna().sum(),
    )
    return (bestellungen,)


@app.cell
def _(beispiel, bestellungen):
    beispiel(
        "Zeilen mit fehlender Menge entfernen",
        "Ohne Menge lässt sich kein Umsatz berechnen. Die Bestellung ohne Region bleibt erhalten, denn ihre Menge ist bekannt.",
        'bestellungen.dropna(subset=["Menge"])',
        bestellungen.dropna(subset=["Menge"]),
    )
    return


@app.cell
def _(beispiel, bestellungen):
    beispiel(
        "Eine fehlende Region kennzeichnen",
        "`assign` gibt eine Kopie mit der geänderten Spalte zurück. `bestellungen` selbst bleibt unverändert.",
        'bestellungen.assign(Region=bestellungen["Region"].fillna("Unbekannt"))',
        bestellungen.assign(Region=bestellungen["Region"].fillna("Unbekannt")),
    )
    return


@app.cell
def _(beispiel, bestellungen):
    beispiel(
        "Warum nicht einfach 0 einsetzen?",
        "`mean()` lässt fehlende Werte aus. Mit 0 behaupten wir, es sei nichts bestellt worden, und der Mittelwert sinkt.",
        'bestellungen["Menge"].mean()\nbestellungen["Menge"].fillna(0).mean()',
        {
            "Mittelwert ohne die Lücke": float(bestellungen["Menge"].mean()),
            "Mittelwert mit 0": float(bestellungen["Menge"].fillna(0).mean()),
        },
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Lückenhafte Fahrtdaten", "jetzt"),
        mo.md("""
    Eine Fahrradvermietung hat sechs Fahrten in `fahrten_roh` gespeichert. Einige Angaben fehlen.

    - `fehlende_anzahl`: Anzahl der fehlenden Werte je Spalte
    - `mit_minuten`: nur Fahrten mit bekannter Dauer. Erwartet: 4 Zeilen
    - `mit_station`: alle Fahrten, fehlende Station als `"Unbekannt"`

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 1“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung, pd):
    fahrten_roh = pd.DataFrame({
        "Station": ["Altmarkt", "Neustadt", None, "Altmarkt", "Bahnhof", "Neustadt"],
        "Radtyp": ["Stadtrad", "E-Bike", "Stadtrad", "E-Bike", "Stadtrad", "Stadtrad"],
        "Kilometer": [3.0, 8.0, 2.0, 6.0, 4.0, 5.0],
        "Minuten": [15, 24, 10, None, 20, None],
    })
    _mit_minuten = fahrten_roh.dropna(subset=["Minuten"])
    loesung(
        1,
        "Lückenhafte Fahrtdaten",
        "`dropna` ohne `subset` würde auch die Fahrt ohne Station entfernen.",
        'fehlende_anzahl = fahrten_roh.isna().sum()\nmit_minuten = fahrten_roh.dropna(subset=["Minuten"])\nmit_station = fahrten_roh.assign(Station=fahrten_roh["Station"].fillna("Unbekannt"))',
        {
            "fehlende_anzahl": fahrten_roh.isna().sum().to_dict(),
            "Zeilen in mit_minuten": len(_mit_minuten),
        },
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Neue Spalten berechnen

    Links steht der neue Spaltenname, rechts der Ausdruck. Pandas rechnet ihn für alle Zeilen aus, ohne `for`-Schleife.

    ```python
    kopie = verkauf.copy()
    kopie["Netto"] = kopie["Umsatz"] / 1.19
    ```

    Mit `copy()` bleibt die geladene Tabelle unverändert.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/05_newcolumn_1.svg", alt="Grafik zur Berechnung einer neuen Spalte aus einer vorhandenen", width=560)),
        mo.md("*Aus einer vorhandenen Spalte entsteht eine neue.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, verkauf):
    _kopie = verkauf.copy()
    _kopie["Netto"] = (_kopie["Umsatz"] / 1.19).round(2)
    beispiel(
        "Eine Spalte umrechnen",
        "Angenommen, der Umsatz enthält 19 % Mehrwertsteuer: Dann ergibt Teilen durch 1,19 den Nettobetrag.",
        'kopie = verkauf.copy()\nkopie["Netto"] = (kopie["Umsatz"] / 1.19).round(2)\nkopie[["Produkt", "Umsatz", "Netto"]].head()',
        _kopie[["Produkt", "Umsatz", "Netto"]].head(),
    )
    return


@app.cell
def _(beispiel, verkauf):
    _geprueft = verkauf.assign(Nachgerechnet=(verkauf["Preis"] * verkauf["Menge"]).round(2))
    beispiel(
        "Zwei Spalten verrechnen",
        "`assign` erstellt Kopie und neue Spalte in einem Schritt. Hier prüfen wir den Umsatz: Er weicht höchstens um 2 Cent ab, weil die Preise gerundet sind.",
        'geprueft = verkauf.assign(Nachgerechnet=(verkauf["Preis"] * verkauf["Menge"]).round(2))\ngeprueft[["Preis", "Menge", "Umsatz", "Nachgerechnet"]].head()',
        _geprueft[["Preis", "Menge", "Umsatz", "Nachgerechnet"]].head(),
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Wie schnell waren die Räder?", "jetzt"),
        mo.md("""
    Ab jetzt arbeiten wir mit `fahrten`: acht vollständige Fahrten der Fahrradvermietung.

    - `mit_tempo`: Kopie von `fahrten` mit der neuen Spalte `Tempo_kmh`, dem Durchschnittstempo in km/h
    - Die erste Fahrt mit 3 km in 15 Minuten ergibt `12.0`

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 2“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung, pd):
    fahrten = pd.DataFrame({
        "Station": ["Altmarkt", "Neustadt", "Bahnhof", "Altmarkt", "Bahnhof", "Neustadt", "Altmarkt", "Neustadt"],
        "Radtyp": ["Stadtrad", "E-Bike", "Stadtrad", "E-Bike", "Stadtrad", "Stadtrad", "Stadtrad", "E-Bike"],
        "Kilometer": [3.0, 8.0, 2.0, 6.0, 4.0, 5.0, 4.5, 10.0],
        "Minuten": [15, 24, 10, 18, 20, 30, 18, 25],
    })
    _mit_tempo = fahrten.copy()
    _mit_tempo["Tempo_kmh"] = _mit_tempo["Kilometer"] / _mit_tempo["Minuten"] * 60
    loesung(
        2,
        "Wie schnell waren die Räder?",
        "Kilometer geteilt durch Minuten ergibt das Tempo pro Minute. Mal 60 wird daraus km/h.",
        'mit_tempo = fahrten.copy()\nmit_tempo["Tempo_kmh"] = mit_tempo["Kilometer"] / mit_tempo["Minuten"] * 60\nmit_tempo.head(4)',
        _mit_tempo.head(4),
    )
    return (fahrten,)


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Zusammenfassen mit Aggregationen

    Eine Aggregation macht aus vielen Werten eine Kennzahl:

    - `sum()` addiert, `mean()` berechnet den Mittelwert.
    - `min()` und `max()` finden den kleinsten und größten Wert.
    - `count()` zählt vorhandene Werte.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/06_aggregate.svg", alt="Grafik zur Zusammenfassung vieler Werte durch Aggregationen", width=600)),
        mo.md("*Viele Einzelwerte werden zu einer Kennzahl.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Mehrere Kennzahlen mit `agg`",
        "`agg` wendet mehrere Aggregationen auf die ausgewählten Spalten an.",
        'verkauf[["Umsatz", "Menge"]].agg(["sum", "mean", "min", "max"]).round(2)',
        verkauf[["Umsatz", "Menge"]].agg(["sum", "mean", "min", "max"]).round(2),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Mit `groupby` vergleichen

    `groupby` arbeitet in drei Schritten:

    1. **Aufteilen:** Zeilen mit gleichem Merkmal bilden eine Gruppe.
    2. **Berechnen:** Jede Gruppe bekommt ihre eigene Kennzahl.
    3. **Zusammensetzen:** Die Ergebnisse stehen in einer neuen Tabelle.

    ```python
    verkauf.groupby("Kategorie")["Umsatz"].sum()
    ```
    """)
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Umsatz pro Kategorie",
        "Jede Kategorie erhält eine eigene Summe. `sort_values` ordnet sie, hier mit dem größten Umsatz zuerst.",
        'summen = verkauf.groupby("Kategorie")["Umsatz"].sum()\nsummen.sort_values(ascending=False).round(2)',
        verkauf.groupby("Kategorie")["Umsatz"].sum().sort_values(ascending=False).round(2),
        nebeneinander=True,
    )
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Nach zwei Merkmalen gruppieren",
        "Eine Liste in `groupby` bildet eine Gruppe für jede vorhandene Kombination aus Region und Kategorie.",
        'gruppen = verkauf.groupby(["Region", "Kategorie"])\ngruppen["Umsatz"].mean().round(2).head(8)',
        verkauf.groupby(["Region", "Kategorie"])["Umsatz"].mean().round(2).head(8),
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Häufigkeiten zählen

    `value_counts()` zählt, wie oft jeder Wert in einer Spalte vorkommt, und sortiert von häufig nach selten.

    `groupby(...).size()` liefert dieselben Anzahlen, sortiert nach dem Gruppennamen.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/06_valuecounts.svg", alt="Grafik zum Zählen von Häufigkeiten mit value_counts", width=600)),
        mo.md("*Jeder Wert wird gezählt.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Zahlungsmethoden zählen",
        "So oft wurde jede Zahlungsmethode verwendet.",
        'verkauf["Zahlungsmethode"].value_counts()',
        verkauf["Zahlungsmethode"].value_counts(),
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Räder und Stationen vergleichen", "jetzt"),
        mo.md("""
    Wieder mit der Tabelle `fahrten`:

    - `km_pro_radtyp`: gefahrene Kilometer je `Radtyp`. Erwartet: E-Bike 24.0, Stadtrad 18.5
    - `fahrten_pro_station`: Anzahl der Fahrten je `Station`. Erwartet: Altmarkt 3, Neustadt 3, Bahnhof 2

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 3“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(fahrten, loesung):
    loesung(
        3,
        "Räder und Stationen vergleichen",
        "Für die Kilometer addieren wir je Gruppe, für die Fahrten zählen wir Zeilen. Gleichwertig: `fahrten.groupby(\"Station\").size()`.",
        'km_pro_radtyp = fahrten.groupby("Radtyp")["Kilometer"].sum()\nfahrten_pro_station = fahrten["Station"].value_counts()',
        {
            "km_pro_radtyp": fahrten.groupby("Radtyp")["Kilometer"].sum().to_dict(),
            "fahrten_pro_station": fahrten["Station"].value_counts().to_dict(),
        },
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## `pivot` · eine Tabelle umstellen

    `pivot` macht aus den Werten einer Spalte neue Spaltenüberschriften. Es rechnet nicht, sondern ordnet nur um.

    Deshalb darf jede Kombination aus Zeile und Spalte **nur einmal** vorkommen.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/07_pivot.svg", alt="Grafik zum Umstellen einer Tabelle mit pivot", width=620)),
        mo.md("*Aus einer langen wird eine breite Tabelle.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, pd):
    _tage = pd.DataFrame({
        "Tag": ["Mo", "Mo", "Di", "Di"],
        "Region": ["Nord", "Süd", "Nord", "Süd"],
        "Bestellungen": [4, 3, 5, 2],
    })
    beispiel(
        "Umstellen ohne zu rechnen",
        "Jede Kombination aus Tag und Region kommt genau einmal vor. Pandas sortiert die Tage alphabetisch.",
        'tage = pd.DataFrame({\n    "Tag": ["Mo", "Mo", "Di", "Di"],\n    "Region": ["Nord", "Süd", "Nord", "Süd"],\n    "Bestellungen": [4, 3, 5, 2],\n})\ntage.pivot(index="Tag", columns="Region", values="Bestellungen")',
        _tage.pivot(index="Tag", columns="Region", values="Bestellungen"),
    )
    return


@app.cell
def _(beispiel, verkauf):
    try:
        verkauf.pivot(index="Region", columns="Kategorie", values="Umsatz")
        _meldung = "Kein Fehler"
    except ValueError as _fehler:
        _meldung = f"ValueError: {_fehler}"
    beispiel(
        "Wenn `pivot` nicht reicht",
        "Aus vielen Regionen gibt es mehrere Bestellungen derselben Kategorie. `pivot` weiß nicht, welchen Umsatz es eintragen soll. Lies wie in Kurstag 4 zuerst die letzte Zeile der Fehlermeldung.",
        'verkauf.pivot(index="Region", columns="Kategorie", values="Umsatz")',
        _meldung,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## `pivot_table` · umstellen und zusammenfassen

    `pivot_table` fasst mehrere Werte je Kombination zusammen. Drei Fragen helfen:

    - Was steht in den **Zeilen** (`index`) und **Spalten** (`columns`)?
    - Welche **Werte** (`values`) kommen hinein?
    - Wie werden sie **zusammengefasst** (`aggfunc`)?

    `fill_value=0` füllt Kombinationen, die nicht vorkommen.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/07_pivot_table.svg", alt="Grafik zur Zusammenfassung mit pivot_table", width=600)),
        mo.md("*Mehrere Werte je Kombination werden zu einem zusammengefasst.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, pd, verkauf):
    _tabelle = pd.pivot_table(
        verkauf,
        index="Region",
        columns="Kategorie",
        values="Umsatz",
        aggfunc="sum",
        fill_value=0,
    ).round(0)
    beispiel(
        "Umsatz nach Region und Kategorie",
        "Hier passt 0: Ohne Bestellung gab es wirklich keinen Umsatz. Das ist etwas anderes als ein unbekannter Wert.",
        'pd.pivot_table(\n    verkauf, index="Region", columns="Kategorie",\n    values="Umsatz", aggfunc="sum", fill_value=0,\n).round(0).head(5)',
        _tabelle.head(5),
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(4, "Kilometer auf einen Blick", "jetzt"),
        mo.md("""
    Vergleiche mit `fahrten`, wie viele Kilometer je Station und Radtyp gefahren wurden.

    - `km_tabelle`: Stationen als Zeilen, Radtypen als Spalten, summierte Kilometer als Werte
    - Am Bahnhof wurde kein E-Bike ausgeliehen. Dort soll `0` stehen.

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 4“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(fahrten, loesung, pd):
    _km_tabelle = pd.pivot_table(
        fahrten, index="Station", columns="Radtyp", values="Kilometer", aggfunc="sum", fill_value=0
    )
    loesung(
        4,
        "Kilometer auf einen Blick",
        "Am Altmarkt gibt es zwei Fahrten mit dem Stadtrad. `pivot` würde hier scheitern, `pivot_table` addiert sie.",
        'km_tabelle = pd.pivot_table(\n    fahrten, index="Station", columns="Radtyp",\n    values="Kilometer", aggfunc="sum", fill_value=0,\n)',
        _km_tabelle,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Häufige Stolperstellen

    - Eine neue Spalte steht links vom `=` in eckigen Klammern: `df["Neu"] = ...`
    - `dropna` und `fillna` geben ein neues Ergebnis zurück. Speichere es unter einem Namen.
    - `count()` zählt nur vorhandene Werte, `size()` zählt alle Zeilen.
    - Nach `groupby` fehlt oft noch die Kennzahl, zum Beispiel `sum()`.
    - Meldet `pivot` doppelte Einträge, hilft `pivot_table` mit `aggfunc`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehmen wir mit

    - Fehlende Werte sind unbekannt. Entfernen oder ersetzen ist eine bewusste Entscheidung.
    - Neue Spalten entstehen aus Ausdrücken für die ganze Tabelle.
    - `groupby` berechnet Kennzahlen je Gruppe, `value_counts` zählt Häufigkeiten.
    - `pivot` stellt um, `pivot_table` stellt um und fasst zusammen.

    **Rückblick:** Welche Gruppen würdest du in deinen eigenen Daten vergleichen?
    """)
    return


if __name__ == "__main__":
    app.run()
