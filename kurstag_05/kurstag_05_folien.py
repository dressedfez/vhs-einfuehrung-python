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
    layout_file="layouts/kurstag_05_folien.slides.json",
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

    def uebung_kopf(nummer, titel, art="uebung", gesamt=2):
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
        <h1 class="vhs-kursstart-title">Kurstag 5<span>Pandas I · Tabellen auswählen</span></h1>
        <p class="vhs-kursstart-summary">Tabellen laden, prüfen und passende Zeilen auswählen.</p>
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

    In Kurstag 4 haben wir eigene Klassen gebaut und Packages importiert. Heute nutzen wir ein fertiges Package: **Pandas** mit der Klasse `DataFrame`.

    Tabellen laden und prüfen, Spalten und Zeilen auswählen, mit Bedingungen filtern. Zum Schluss steuern wir die Auswahl mit interaktiven Elementen.

    **Leitfrage:** Welche Bestellungen passen zu unserer Frage?

    **Nächstes Mal in Kurstag 6:** fehlende Werte, neue Spalten, Gruppen und Pivot-Tabellen.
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

    Im Terminal im Ordner `kurstag_05`:

    ```sh
    uvx marimo run --sandbox kurstag_05_folien.py
    ```

    Für Live-Coding und die Folienansicht:

    ```sh
    uvx marimo edit --sandbox kurstag_05_folien.py
    ```

    `--sandbox` installiert Pandas automatisch mit. Mit den Pfeiltasten blättern. **C** öffnet den Code der aktuellen Zelle; **Shift+Enter** führt sie aus.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Von der Tabelle zur Erkenntnis

    Eine Datenanalyse beginnt mit einer Frage. Dann prüfen wir, welche Daten dazu passen, wählen die nötigen Zeilen und Spalten aus und fassen die Ergebnisse zusammen.

    **Beispiel:** Welche Bestellungen aus Hamburg brachten mehr als 500 Euro Umsatz?
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/datenanalyse-ablauf.svg", alt="Ablauf einer Datenanalyse von der Datensammlung bis zur Kommunikation", width=460)),
        mo.md("*Heute geht es um das Laden, Prüfen und Auswählen, in Kurstag 6 um das Bereinigen und Auswerten.*"),
    ], gap=1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Series und DataFrame

    - **Series:** eine einzelne Spalte mit Index und Werten.
    - **DataFrame:** eine Tabelle aus mehreren benannten Series.

    Der Index kennzeichnet die Zeilen. Spaltennamen beschreiben, welche Information in jeder Spalte steht.
    """),
        mo.hstack([
            mo.image(src=mo.notebook_dir() / "public/01_table_series.svg", alt="Schematische Darstellung einer Series als einzelne beschriftete Spalte", width=150),
            mo.image(src=mo.notebook_dir() / "public/01_table_dataframe.svg", alt="Schematische Darstellung eines DataFrames mit Zeilen, Spalten und Index", width=300),
        ], justify="center", gap=2),
        mo.md("*Links eine Series, rechts ein DataFrame aus mehreren Spalten.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, pd):
    _besuche = pd.Series([12, 18, 15], index=["Mo", "Di", "Mi"], name="Besuche")
    beispiel(
        "Eine Series erstellen",
        "Werte, Index und Name machen aus einer Liste eine beschriftete Spalte.",
        'pd.Series([12, 18, 15], index=["Mo", "Di", "Mi"], name="Besuche")',
        _besuche,
    )
    return


@app.cell
def _(beispiel, pd):
    _kurse = pd.DataFrame({"Kurs": ["Python", "Excel"], "Teilnehmende": [12, 16]})
    beispiel(
        "Ein DataFrame aus einem Dictionary",
        "Jeder Schlüssel wird zu einem Spaltennamen. Die Listen liefern die Werte der Spalten.",
        'pd.DataFrame({"Kurs": ["Python", "Excel"], "Teilnehmende": [12, 16]})',
        _kurse,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Tabellen aus Dateien lesen

    Meist liegen Daten schon in einer Datei. Pandas liest unter anderem CSV und Excel:

    ```python
    import pandas as pd

    pd.read_csv("verkauf.csv")
    pd.read_excel("verkauf.xlsx", sheet_name="Tabelle1")
    ```

    Der Dateiname ist relativ zu dem Ordner, in dem das Notebook gestartet wurde.
    """)
    return


@app.cell
def _(beispiel, mo, pd):
    verkauf = pd.read_excel(mo.notebook_dir() / "online_shop_verkaufsdaten.xlsx", sheet_name="Verkaufsdaten")
    beispiel(
        "Die Verkaufsdaten laden",
        "Jede Zeile ist eine Bestellung in einem Online-Shop. `head()` zeigt die ersten fünf Zeilen.",
        'verkauf = pd.read_excel("online_shop_verkaufsdaten.xlsx", sheet_name="Verkaufsdaten")\nverkauf.head()',
        verkauf.head(),
    )
    return (verkauf,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Erst die Daten prüfen

    - `shape` nennt die Anzahl der Zeilen und Spalten.
    - `head()` und `tail()` zeigen die ersten und letzten Zeilen.
    - `info()` nennt Spalten, Datentypen und vorhandene Werte.
    - `describe()` fasst Zahlenspalten zusammen.

    So fällt früh auf, wenn Werte fehlen oder eine Spalte einen unerwarteten Typ hat.
    """)
    return


@app.cell
def _(beispiel, verkauf):
    import io as _io

    _puffer = _io.StringIO()
    verkauf.info(buf=_puffer)
    beispiel(
        "Spalten und Datentypen prüfen",
        "Alle Spalten haben 250 Werte, es fehlt also nichts. `object` bedeutet hier Text: Auch `Datum` wurde als Text eingelesen.",
        "verkauf.info()",
        _puffer.getvalue().strip(),
        nebeneinander=True,
    )
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Kennzahlen mit `describe()`",
        "`mean` ist der Mittelwert, `50%` der Median. Beim Umsatz liegt der Mittelwert weit über dem Median: Wenige große Bestellungen ziehen ihn nach oben.",
        'spalten = ["Preis", "Menge", "Umsatz"]\nverkauf[spalten].describe().round(2)',
        verkauf[["Preis", "Menge", "Umsatz"]].describe().round(2),
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Spalten auswählen

    ```python
    verkauf["Produkt"]              # ein Name: Series
    verkauf[["Produkt", "Umsatz"]]  # Liste von Namen: DataFrame
    ```

    Die äußeren Klammern wählen aus, die innere Liste nennt die Spalten.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/03_subset_columns.svg", alt="Grafik zur Auswahl bestimmter Spalten eines DataFrames", width=620)),
        mo.md("*Die Auswahl behält alle Zeilen, aber nur bestimmte Spalten.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Zwei Spalten auswählen",
        "Wir behalten den Produktnamen und den Umsatz jeder Bestellung.",
        'verkauf[["Produkt", "Umsatz"]].head()',
        verkauf[["Produkt", "Umsatz"]].head(),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## `loc` und `iloc`

    In `df.loc[zeilen, spalten]` stehen Zeilen und Spalten durch ein Komma getrennt.

    | | wählt nach | Ende eines Bereichs |
    | --- | --- | --- |
    | `loc` | **Labels**, also Index und Spaltennamen | eingeschlossen |
    | `iloc` | **Positionen** ab 0 | ausgeschlossen, wie bei Listen |

    Spaltennamen mit `loc` bleiben auch dann richtig, wenn sich die Reihenfolge der Spalten ändert.
    """)
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Mit `loc` nach Labels auswählen",
        "Der Bereich `0:4` enthält beide Enden, also fünf Zeilen.",
        'verkauf.loc[0:4, ["Produkt", "Umsatz"]]',
        verkauf.loc[0:4, ["Produkt", "Umsatz"]],
    )
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Mit `iloc` nach Positionen auswählen",
        "Dieselbe Auswahl: Zeilen 0 bis 4, dazu die Spalten an Position 1 und 5. Die Endposition 5 gehört bei den Zeilen nicht mehr dazu.",
        "verkauf.iloc[0:5, [1, 5]]",
        verkauf.iloc[0:5, [1, 5]],
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Wandertouren ansehen", "jetzt"),
        mo.md("""
    Im Arbeitsheft liegt eine kleine Tabelle `touren` mit sechs Wandertouren.

    - `uebersicht`: alle Touren, nur die Spalten `Tour` und `Stunden`
    - `erste_drei`: nur die ersten drei Touren, mit `Tour` und `Strecke_km`

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 1“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung, pd):
    touren = pd.DataFrame({
        "Tour": ["Talrunde", "Felsenweg", "Seeblick", "Waldpfad", "Gipfeltour", "Mühlenweg"],
        "Strecke_km": [6.5, 12.0, 8.0, 4.5, 15.5, 9.0],
        "Stunden": [2.0, 4.5, 2.5, 1.5, 6.0, 3.0],
        "Schwierigkeit": ["leicht", "schwer", "leicht", "leicht", "schwer", "mittel"],
    })
    loesung(
        1,
        "Wandertouren ansehen",
        "Bei `loc` ist das Ende eingeschlossen, deshalb `0:2` für drei Zeilen. Gleichwertig: `touren.iloc[0:3, [0, 1]]`.",
        'uebersicht = touren[["Tour", "Stunden"]]\nerste_drei = touren.loc[0:2, ["Tour", "Strecke_km"]]\nerste_drei',
        touren.loc[0:2, ["Tour", "Strecke_km"]],
    )
    return (touren,)


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Zeilen mit einer Bedingung filtern

    Ein Vergleich ergibt für jede Zeile `True` oder `False`. Diese **Maske** wählt die passenden Zeilen aus.

    ```python
    maske = verkauf["Umsatz"] > 500
    verkauf.loc[maske]
    ```

    Lies die Maske als Frage: „Ist der Umsatz dieser Bestellung größer als 500?“
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/03_subset_rows.svg", alt="Grafik zum Filtern passender Zeilen eines DataFrames", width=620)),
        mo.md("*Nur Zeilen mit `True` bleiben übrig. Das kennst du von `filter` aus Kurstag 3.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, verkauf):
    _maske = verkauf["Umsatz"] > 500
    beispiel(
        "Bestellungen über 500 Euro",
        "Vor dem Komma steht die Maske, danach stehen die gewünschten Spalten.",
        'maske = verkauf["Umsatz"] > 500\nverkauf.loc[maske, ["Produkt", "Region", "Umsatz"]].head()',
        verkauf.loc[_maske, ["Produkt", "Region", "Umsatz"]].head(),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Mehrere Bedingungen verbinden

    - `&` bedeutet **und**, `|` bedeutet **oder**, `~` bedeutet **nicht**.
    - Jede Bedingung steht in Klammern.

    ```python
    (verkauf["Region"] == "Hamburg") & (verkauf["Umsatz"] > 500)
    ```

    Die Wörter `and`, `or` und `not` funktionieren mit einer ganzen Series nicht.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/03_subset_columns_rows.svg", alt="Grafik zur gemeinsamen Auswahl von Zeilen und Spalten", width=620)),
        mo.md("*Zeilen filtern und Spalten wählen lassen sich verbinden.*"),
    ], gap=1)
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Beide Bedingungen müssen zutreffen",
        "Übrig bleiben Bestellungen aus Hamburg mit mehr als 500 Euro Umsatz.",
        'verkauf.loc[\n    (verkauf["Region"] == "Hamburg") & (verkauf["Umsatz"] > 500),\n    ["Produkt", "Kategorie", "Umsatz"],\n].head()',
        verkauf.loc[
            (verkauf["Region"] == "Hamburg") & (verkauf["Umsatz"] > 500),
            ["Produkt", "Kategorie", "Umsatz"],
        ].head(),
    )
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Mehrere erlaubte Werte mit `isin`",
        "`isin` prüft, ob ein Wert in einer Liste vorkommt. Das ist kürzer als mehrere Vergleiche mit `|`.",
        'verkauf.loc[verkauf["Region"].isin(["Dresden", "Leipzig"]), ["Produkt", "Region"]].head()',
        verkauf.loc[verkauf["Region"].isin(["Dresden", "Leipzig"]), ["Produkt", "Region"]].head(),
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Passende Touren finden", "jetzt"),
        mo.md("""
    Wieder mit der Tabelle `touren`, jeweils nur die Spalten `Tour` und `Stunden`:

    - `kurz_und_leicht`: leichte Touren mit höchstens 7 km. Erwartet: Talrunde, Waldpfad
    - `mittel_oder_kurz`: Touren, die mittelschwer sind oder weniger als 2 Stunden dauern. Erwartet: Waldpfad, Mühlenweg

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 2“ bearbeiten, ca. 15 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung, touren):
    _maske_und = (touren["Schwierigkeit"] == "leicht") & (touren["Strecke_km"] <= 7)
    _maske_oder = (touren["Schwierigkeit"] == "mittel") | (touren["Stunden"] < 2)
    _kurz_und_leicht = touren.loc[_maske_und, ["Tour", "Stunden"]]
    _mittel_oder_kurz = touren.loc[_maske_oder, ["Tour", "Stunden"]]
    loesung(
        2,
        "Passende Touren finden",
        "„Höchstens 7“ schließt die 7 ein, deshalb `<=`. Bei `|` genügt eine der beiden Bedingungen.",
        'maske_und = (touren["Schwierigkeit"] == "leicht") & (touren["Strecke_km"] <= 7)\nkurz_und_leicht = touren.loc[maske_und, ["Tour", "Stunden"]]\nmaske_oder = (touren["Schwierigkeit"] == "mittel") | (touren["Stunden"] < 2)\nmittel_oder_kurz = touren.loc[maske_oder, ["Tour", "Stunden"]]',
        {
            "kurz_und_leicht": list(_kurz_und_leicht["Tour"]),
            "mittel_oder_kurz": list(_mittel_oder_kurz["Tour"]),
        },
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Interaktiv filtern

    Auswahlfelder aus Kurstag 2 liefern die Werte für unsere Filter. Ändert sich die Auswahl, rechnet marimo die Tabelle neu.

    **Beobachte:** Welche Zeilen bleiben übrig, wenn du Region oder Kategorien änderst?
    """)
    return


@app.cell(hide_code=True)
def _(mo, verkauf):
    auswahl_region = mo.ui.dropdown(
        options=["Alle", *sorted(verkauf["Region"].unique())], value="Alle", label="Region"
    )
    auswahl_kategorie = mo.ui.multiselect(
        options=sorted(verkauf["Kategorie"].unique()),
        value=["Audio", "Computer"],
        label="Kategorien (leer = alle)",
    )
    return auswahl_kategorie, auswahl_region


@app.cell
def _(auswahl_kategorie, auswahl_region, mo, verkauf):
    _treffer = verkauf[["Produkt", "Kategorie", "Region", "Umsatz"]]
    if auswahl_region.value != "Alle":
        _treffer = _treffer.loc[_treffer["Region"] == auswahl_region.value]
    if auswahl_kategorie.value:
        _treffer = _treffer.loc[_treffer["Kategorie"].isin(auswahl_kategorie.value)]

    mo.vstack(
        [
            mo.hstack([auswahl_region, auswahl_kategorie], widths=[1, 2], gap=1),
            mo.md(f"**{len(_treffer)} Treffer · erste 8 Zeilen**"),
            _treffer.head(8),
        ],
        gap=1,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Auswahl speichern

    ```python
    treffer.to_csv("auswahl.csv", index=False)
    treffer.to_excel("auswahl.xlsx", index=False)
    ```

    `index=False` verhindert, dass der Zeilenindex als zusätzliche Spalte in der Datei landet.
    """)
    return


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "So sieht der CSV-Text aus",
        "Ohne Dateinamen gibt `to_csv` den Text zurück, statt eine Datei zu schreiben.",
        'verkauf[["Produkt", "Region", "Umsatz"]].head(3).to_csv(index=False)',
        verkauf[["Produkt", "Region", "Umsatz"]].head(3).to_csv(index=False),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehmen wir mit

    - `shape`, `head`, `info` und `describe` helfen, eine Tabelle zuerst zu prüfen.
    - `loc` wählt nach Labels, `iloc` nach Positionen.
    - Masken filtern Zeilen; `&`, `|` und `~` verbinden Bedingungen.
    - Auswahlfelder machen einen Filter interaktiv.

    **Rückblick:** Welche Spalten und Bedingungen brauchst du für deine nächste Datenfrage?
    """)
    return


if __name__ == "__main__":
    app.run()
