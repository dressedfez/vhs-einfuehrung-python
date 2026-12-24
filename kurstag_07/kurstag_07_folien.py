# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo",
#     "matplotlib==3.10.8",
#     "openpyxl==3.1.5",
#     "pandas==2.3.3",
#     "plotly==6.5.0",
#     "seaborn==0.13.2",
# ]
# ///

# Zellenausdrücke und Rückgaben gehören zum marimo-Notebook-Format.
# ruff: noqa: B018, PLR1711, UP003

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    width="medium",
    layout_file="layouts/kurstag_07_folien.slides.json",
    css_file="layouts/folien.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    import pprint as _pprint
    import matplotlib.pyplot as plt
    import pandas as pd
    import plotly.express as px
    import seaborn as sns

    # Einheitliche Größe, Beschriftungen passen immer ins Bild
    plt.rc("figure", figsize=(5, 3.6))
    plt.rc("figure.constrained_layout", use=True)

    def _ausgabe(ergebnis):
        """Tabellen als HTML, Diagramme unverändert, alles andere als Text anzeigen."""
        if isinstance(ergebnis, pd.DataFrame):
            tabelle = ergebnis.to_html(border=0)
            return mo.Html(
                "<style>.vhs-tabelle table{border-collapse:collapse;font-size:.95rem}"
                ".vhs-tabelle th,.vhs-tabelle td{padding:.25rem .8rem;text-align:right;"
                "border-bottom:1px solid #d7e3ef}.vhs-tabelle th{color:#082f5b;background:#f0f5fb}"
                f"</style><div class='vhs-tabelle'>{tabelle}</div>"
            )
        if isinstance(ergebnis, pd.Series):
            ergebnis = ergebnis.to_string()  # alle Zeilen zeigen
        if isinstance(ergebnis, str):
            text = str(ergebnis)
        elif isinstance(ergebnis, (dict, list, tuple, int, float)):
            text = _pprint.pformat(ergebnis, width=88, compact=True, sort_dicts=False)
        else:
            return ergebnis
        return mo.md(f"```text\n{text}\n```")

    def _code_und_ergebnis(erklaerung, code, ergebnis, nebeneinander):
        """Mit nebeneinander=True steht das Ergebnis rechts, zum Beispiel ein Diagramm."""
        code_block = mo.md(f"**Python-Code**\n\n```python\n{code}\n```")
        ergebnis_block = mo.vstack([mo.md("**Ergebnis**"), _ausgabe(ergebnis)])
        if nebeneinander:
            beide = mo.hstack([code_block, ergebnis_block], widths="equal", gap=2)
        else:
            beide = mo.vstack([code_block, ergebnis_block])
        return [mo.md(erklaerung), beide]

    def beispiel(titel, erklaerung, code, ergebnis, nebeneinander=False):
        return mo.vstack([
            mo.md(f"## {titel}"),
            *_code_und_ergebnis(erklaerung, code, ergebnis, nebeneinander),
        ])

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

    def loesung(nummer, titel, erklaerung, code, ergebnis, nebeneinander=False):
        return mo.vstack([
            uebung_kopf(nummer, titel, "loesung"),
            *_code_und_ergebnis(erklaerung, code, ergebnis, nebeneinander),
        ])
    return beispiel, loesung, pd, plt, px, sns, uebung_kopf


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
        <h1 class="vhs-kursstart-title">Kurstag 7<span>Daten visualisieren</span></h1>
        <p class="vhs-kursstart-summary">Mit Matplotlib, Seaborn und Plotly aus Tabellen verständliche Diagramme machen.</p>
        <div class="vhs-kursstart-motto">Frage <b>·</b> Diagramm <b>·</b> Aussage</div>
      </div>
      <div class="vhs-kursstart-art" aria-hidden="true"><div class="vhs-kursstart-core">vis</div><i class="vhs-kursstart-dot one"></i><i class="vhs-kursstart-dot two"></i><i class="vhs-kursstart-dot three"></i><i class="vhs-kursstart-dot four"></i><i class="vhs-kursstart-dot five"></i></div>
    </section>
    """
    mo.Html(_cover_html.replace("__VHS_LOGO__", _logo_data))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Unser Weg heute

    Zuerst stellen wir eine Frage, dann wählen wir das passende Diagramm. Wir zeichnen Linien, Balken, Verteilungen und Punktwolken und machen Diagramme zum Schluss interaktiv.

    **Leitfrage:** Welches Diagramm zeigt die Antwort auf meine Frage?

    **Nächstes Mal in Kurstag 8:** Ein Modell lernt aus Beispielen.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Gemeinsam am Rechner

    - Zu zweit: Eine Person tippt, die andere erklärt und prüft.
    - Nach jeder Übung die Rollen wechseln.
    - Erst überlegen, wie das Diagramm aussehen müsste, dann ausführen und vergleichen.
    - Bei einem Fehler die erste rote Zelle lesen und dort beginnen.

    **Schon Erfahrung?** Bearbeite das Datenprojekt im Arbeitsheft.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das Notebook öffnen

    Im Terminal im Ordner `kurstag_07`:

    ```sh
    uvx marimo run --sandbox kurstag_07_folien.py
    ```

    Für Live-Coding und die Folienansicht:

    ```sh
    uvx marimo edit --sandbox kurstag_07_folien.py
    ```

    `--sandbox` installiert Pandas, Matplotlib, Seaborn und Plotly automatisch mit. Mit den Pfeiltasten blättern. **C** öffnet den Code der aktuellen Zelle; **Shift+Enter** führt sie aus.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Kurz zurück zu Kurstag 6

    ```python
    verkauf.groupby("Region")["Umsatz"].sum()     # Summe je Gruppe
    verkauf["Zahlungsmethode"].value_counts()     # Häufigkeiten zählen
    verkauf.assign(Neu=verkauf["Preis"] * 2)      # Kopie mit neuer Spalte
    ```

    Heute zeichnen wir solche Ergebnisse. Fast immer gilt: **erst zusammenfassen, dann zeichnen.**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Die Frage bestimmt das Diagramm

    | Frage | Diagramm | Beispiel |
    | --- | --- | --- |
    | Wie verändert sich etwas? | Linie | Umsatz je Monat |
    | Welche Gruppe hat mehr? | Balken | Umsatz je Region |
    | Wie verteilen sich die Werte? | Histogramm, Boxplot | Umsatz je Bestellung |
    | Hängen zwei Zahlen zusammen? | Streudiagramm | Preis und Menge |
    """)
    return


@app.cell
def _(beispiel, mo, pd):
    verkauf = pd.read_excel(
        mo.notebook_dir() / "data/online_shop_verkaufsdaten.xlsx", sheet_name="Verkaufsdaten"
    )
    verkauf["Datum"] = pd.to_datetime(verkauf["Datum"])
    beispiel(
        "Die Verkaufsdaten laden",
        "Wir nutzen die Verkaufsdaten aus Kurstag 5 und 6. `to_datetime` macht aus Text echte Datumswerte. Die beiden `plt.rc`-Zeilen legen Größe und Ränder für alle Diagramme fest.",
        'import pandas as pd\nimport matplotlib.pyplot as plt\n\nplt.rc("figure", figsize=(5, 3.6))\nplt.rc("figure.constrained_layout", use=True)\n\nverkauf = pd.read_excel(\n    "data/online_shop_verkaufsdaten.xlsx",\n    sheet_name="Verkaufsdaten",\n)\nverkauf["Datum"] = pd.to_datetime(verkauf["Datum"])\nverkauf[["Datum", "Kategorie", "Umsatz"]].head(4)',
        verkauf[["Datum", "Kategorie", "Umsatz"]].head(4),
        nebeneinander=True,
    )
    return (verkauf,)


@app.cell
def _(beispiel, verkauf):
    beispiel(
        "Ein erster Blick auf die Verkaufsdaten",
        "Jeder Punkt ist eine Bestellung. Pandas zeichnet die ganze Tabelle mit einem Befehl. Einzelne große Bestellungen fallen sofort auf. Ob ein Monat besser lief als ein anderer, ist so kaum zu erkennen. Dafür fassen wir die Daten gleich zusammen.",
        'verkauf.plot(\n    kind="scatter",\n    x="Datum",\n    y="Umsatz",\n    alpha=0.5,\n    rot=45,\n    title="Alle Bestellungen im Jahr 2024",\n    xlabel="Datum",\n    ylabel="Umsatz in Euro",\n)',
        verkauf.plot(
            kind="scatter",
            x="Datum",
            y="Umsatz",
            alpha=0.5,
            rot=45,
            title="Alle Bestellungen im Jahr 2024",
            xlabel="Datum",
            ylabel="Umsatz in Euro",
        ),
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Figure und Axes

    `plt.subplots()` liefert zwei Dinge, die wir meist `fig` und `ax` nennen:

    - **`fig`** (Figure) ist das ganze Bild. Wir zeigen es am Ende der Zelle an.
    - **`ax`** (Axes) ist die Zeichenfläche mit x- und y-Achse. Mit `ax` zeichnen und beschriften wir.

    ```python
    fig, ax = plt.subplots()   # leeres Bild mit einer Zeichenfläche
    ax.plot(x_werte, y_werte)  # zeichnen
    ax.set(title="...")        # beschriften
    fig                        # anzeigen
    ```
    """)
    return


@app.cell
def _(beispiel, plt):
    _tage = ["Mo", "Di", "Mi", "Do"]
    _werte = [3, 5, 4, 7]

    _fig, _ax = plt.subplots()
    _ax.plot(_tage, _werte, marker="o")
    _ax.set(
        title="Bestellungen pro Tag",
        xlabel="Wochentag",
        ylabel="Anzahl Bestellungen",
        ylim=(0, 8),
    )
    beispiel(
        "Das erste Diagramm",
        "Vier Tage, vier Werte: `plot` verbindet die Punkte mit einer Linie. `marker=\"o\"` zeichnet die Punkte dazu.",
        'tage = ["Mo", "Di", "Mi", "Do"]\nwerte = [3, 5, 4, 7]\n\nfig, ax = plt.subplots()\nax.plot(tage, werte, marker="o")\nax.set(\n    title="Bestellungen pro Tag",\n    xlabel="Wochentag",\n    ylabel="Anzahl Bestellungen",\n    ylim=(0, 8),\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell
def _(beispiel, verkauf):
    _monate = verkauf.assign(Monat=verkauf["Datum"].dt.month)
    umsatz_monat = _monate.groupby("Monat")["Umsatz"].sum()
    beispiel(
        "Erst zusammenfassen: Umsatz je Monat",
        "`dt.month` holt den Monat aus dem Datum. Alle Bestellungen stammen aus 2024, deshalb genügt die Monatszahl.",
        'monate = verkauf.assign(Monat=verkauf["Datum"].dt.month)\numsatz_monat = monate.groupby("Monat")["Umsatz"].sum()\numsatz_monat.round(2)',
        umsatz_monat.round(2),
        nebeneinander=True,
    )
    return (umsatz_monat,)


@app.cell
def _(beispiel, plt, umsatz_monat):
    _fig, _ax = plt.subplots()
    _ax.plot(umsatz_monat.index, umsatz_monat, marker="o")
    _ax.set(
        title="Umsatz je Monat im Jahr 2024",
        xlabel="Monat",
        ylabel="Umsatz in Euro",
        xticks=range(1, 13),
        ylim=(0, 35000),
    )
    beispiel(
        "Dann zeichnen: Umsatz im Jahresverlauf",
        "Der Index von `umsatz_monat` enthält die Monate, die Werte sind die Umsätze. `xticks` beschriftet jeden Monat, `ylim` lässt die Achse bei null beginnen.",
        'fig, ax = plt.subplots()\nax.plot(umsatz_monat.index, umsatz_monat, marker="o")\nax.set(\n    title="Umsatz je Monat im Jahr 2024",\n    xlabel="Monat",\n    ylabel="Umsatz in Euro",\n    xticks=range(1, 13),\n    ylim=(0, 35000),\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Titel, Achsen und Einheiten

    Wer die Grafik zum ersten Mal sieht, soll drei Fragen sofort beantworten können:

    - **Was** wird gezeigt? Der Titel nennt den Inhalt, nicht nur „Diagramm“.
    - **Welche Einheit** haben die Werte? `Umsatz in Euro` ist genauer als `Wert`.
    - **Welcher Zeitraum** oder welche Gruppen sind gemeint?

    Alles zusammen setzt `ax.set(title=..., xlabel=..., ylabel=...)`.
    """)
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Zwei Wochen im Freibad", "jetzt"),
        mo.md("""
    Ein ausgedachtes Freibad hat an 14 Tagen im Juli gezählt. Die Tabelle `freibad` hat die Spalten `Tag`, `Wetter`, `Temperatur` und `Besucher`.

    **Frage:** Wie haben sich die Besucherzahlen entwickelt?

    - Zeichne eine Linie: `Tag` auf der x-Achse, `Besucher` auf der y-Achse
    - Ergänze einen Titel und beide Achsenbeschriftungen

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 1“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung, pd, plt):
    freibad = pd.DataFrame({
        "Tag": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
        "Wetter": [
            "sonnig", "sonnig", "wolkig", "Regen", "wolkig", "sonnig", "sonnig",
            "sonnig", "Regen", "Regen", "wolkig", "sonnig", "sonnig", "wolkig",
        ],
        "Temperatur": [27, 29, 24, 18, 22, 28, 31, 33, 20, 17, 23, 26, 30, 25],
        "Besucher": [420, 480, 260, 60, 210, 450, 590, 640, 90, 30, 230, 360, 560, 300],
    })
    _fig, _ax = plt.subplots()
    _ax.plot(freibad["Tag"], freibad["Besucher"], marker="o")
    _ax.set(
        title="Besucher im Freibad",
        xlabel="Tag im Juli",
        ylabel="Anzahl Besucher",
    )
    loesung(
        1,
        "Zwei Wochen im Freibad",
        "Eine Linie passt, weil die Tage aufeinander folgen. An den Regentagen 4, 9 und 10 bricht sie ein.",
        'fig, ax = plt.subplots()\nax.plot(freibad["Tag"], freibad["Besucher"], marker="o")\nax.set(\n    title="Besucher im Freibad",\n    xlabel="Tag im Juli",\n    ylabel="Anzahl Besucher",\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return (freibad,)


@app.cell
def _(beispiel, plt, verkauf):
    _umsatz = verkauf.groupby("Region")["Umsatz"].sum()
    _umsatz = _umsatz.sort_values(ascending=False)

    _fig, _ax = plt.subplots()
    _ax.bar(_umsatz.index, _umsatz)
    _ax.set(
        title="Umsatz nach Region",
        xlabel="Region",
        ylabel="Umsatz in Euro",
    )
    _ax.tick_params(axis="x", rotation=45)
    beispiel(
        "Regionen mit Balken vergleichen",
        "Balken vergleichen Gruppen. Sortiert ist die Reihenfolge sofort zu erkennen.",
        'umsatz = verkauf.groupby("Region")["Umsatz"].sum()\numsatz = umsatz.sort_values(ascending=False)\n\nfig, ax = plt.subplots()\nax.bar(umsatz.index, umsatz)\nax.set(\n    title="Umsatz nach Region",\n    xlabel="Region",\n    ylabel="Umsatz in Euro",\n)\nax.tick_params(axis="x", rotation=45)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell
def _(beispiel, plt, verkauf):
    _umsatz = verkauf.groupby("Kategorie")["Umsatz"].sum()
    _umsatz = _umsatz.sort_values()

    _fig, _ax = plt.subplots()
    _ax.barh(_umsatz.index, _umsatz)
    _ax.set(
        title="Umsatz nach Kategorie",
        xlabel="Umsatz in Euro",
    )
    beispiel(
        "Waagerechte Balken",
        "`barh` legt die Balken quer. Lange Namen bleiben so gut lesbar. Matplotlib zeichnet von unten nach oben, deshalb steht der größte Wert oben.",
        'umsatz = verkauf.groupby("Kategorie")["Umsatz"].sum()\numsatz = umsatz.sort_values()\n\nfig, ax = plt.subplots()\nax.barh(umsatz.index, umsatz)\nax.set(\n    title="Umsatz nach Kategorie",\n    xlabel="Umsatz in Euro",\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell
def _(beispiel, plt, verkauf):
    _anzahl = verkauf["Zahlungsmethode"].value_counts()

    _fig, _ax = plt.subplots()
    _anzahl.plot(kind="barh", ax=_ax)
    _ax.set(
        title="Bestellungen nach Zahlungsmethode",
        xlabel="Anzahl Bestellungen",
        ylabel="",
    )
    beispiel(
        "Schneller Entwurf mit Pandas",
        "Pandas kann Ergebnisse direkt zeichnen und benutzt dafür Matplotlib. Mit `ax=ax` landet das Diagramm auf unserer Zeichenfläche.",
        'anzahl = verkauf["Zahlungsmethode"].value_counts()\n\nfig, ax = plt.subplots()\nanzahl.plot(kind="barh", ax=ax)\nax.set(\n    title="Bestellungen nach Zahlungsmethode",\n    xlabel="Anzahl Bestellungen",\n    ylabel="",\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Sonne, Wolken oder Regen?", "jetzt"),
        mo.md("""
    **Frage:** Bei welchem Wetter kommen im Durchschnitt die meisten Besucher?

    - `besucher_wetter`: mittlere Besucherzahl je `Wetter`. Erwartet: sonnig 500, wolkig 250, Regen 60
    - Zeichne daraus ein Balkendiagramm mit Titel und Achsenbeschriftungen

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 2“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(freibad, loesung, plt):
    _gruppen = freibad.groupby("Wetter")
    _besucher_wetter = _gruppen["Besucher"].mean()

    _fig, _ax = plt.subplots()
    _ax.bar(_besucher_wetter.index, _besucher_wetter)
    _ax.set(
        title="Besucher nach Wetter",
        xlabel="Wetter",
        ylabel="Besucher pro Tag (Mittelwert)",
    )
    loesung(
        2,
        "Sonne, Wolken oder Regen?",
        "Erst je Wetter den Mittelwert berechnen, dann zeichnen. Gleichwertig: `besucher_wetter.plot(kind=\"bar\", ax=ax)`.",
        'gruppen = freibad.groupby("Wetter")\nbesucher_wetter = gruppen["Besucher"].mean()\n\nfig, ax = plt.subplots()\nax.bar(besucher_wetter.index, besucher_wetter)\nax.set(\n    title="Besucher nach Wetter",\n    xlabel="Wetter",\n    ylabel="Besucher pro Tag (Mittelwert)",\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Verteilungen mit dem Histogramm

    Ein Histogramm teilt die Zahlen in gleich breite Bereiche. Die Höhe eines Balkens zeigt, **wie viele** Werte in den Bereich fallen.

    `bins` legt fest, wie viele Bereiche es gibt. Mit sehr wenigen verschwinden Unterschiede, mit sehr vielen wird das Bild unruhig.

    **Unterschied zum Balkendiagramm:** Dort steht jeder Balken für eine Gruppe, hier für einen Zahlenbereich.
    """)
    return


@app.cell
def _(beispiel, plt, verkauf):
    _fig, _ax = plt.subplots()
    _ax.hist(verkauf["Umsatz"], bins=20, edgecolor="white")
    _ax.set(
        title="Umsatz je Bestellung",
        xlabel="Umsatz in Euro",
        ylabel="Anzahl Bestellungen",
    )
    beispiel(
        "Wie hoch sind typische Bestellungen?",
        "Viele Bestellungen sind klein, wenige sehr groß. Der Mittelwert allein würde das nicht zeigen.",
        'fig, ax = plt.subplots()\nax.hist(verkauf["Umsatz"], bins=20, edgecolor="white")\nax.set(\n    title="Umsatz je Bestellung",\n    xlabel="Umsatz in Euro",\n    ylabel="Anzahl Bestellungen",\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Verteilungen vergleichen mit dem Boxplot

    Ein Boxplot fasst eine Verteilung mit wenigen Strichen zusammen:

    - **Linie in der Box:** der Median. Die Hälfte der Werte liegt darunter, die Hälfte darüber.
    - **Box:** die mittlere Hälfte aller Werte.
    - **Striche nach außen:** der übliche Bereich.
    - **Einzelne Punkte:** auffällig große oder kleine Werte.

    Die Bibliothek **Seaborn** zeichnet Boxplots mit einer Zeile. Sie baut auf Matplotlib auf, deshalb funktionieren `fig` und `ax` wie gewohnt.
    """)
    return


@app.cell
def _(beispiel, plt, sns, verkauf):
    _fig, _ax = plt.subplots()
    sns.boxplot(
        data=verkauf,
        x="Umsatz",
        y="Kategorie",
        ax=_ax,
    )
    _ax.set(
        title="Umsatz je Bestellung nach Kategorie",
        xlabel="Umsatz in Euro",
        ylabel="",
    )
    beispiel(
        "Bestellungen je Kategorie vergleichen",
        "Computer und Smartphones haben die höchsten Mediane. Beim Zubehör liegen viele Bestellungen dicht beieinander, einige sind deutlich größer.",
        'import seaborn as sns\n\nfig, ax = plt.subplots()\nsns.boxplot(\n    data=verkauf,\n    x="Umsatz",\n    y="Kategorie",\n    ax=ax,\n)\nax.set(\n    title="Umsatz je Bestellung nach Kategorie",\n    xlabel="Umsatz in Euro",\n    ylabel="",\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Zusammenhänge mit dem Streudiagramm

    Jeder Punkt steht für eine Zeile der Tabelle. Seine Lage zeigt zwei Zahlen gleichzeitig.

    - Steigen die Punkte nach rechts an, wachsen beide Werte gemeinsam.
    - Fallen sie ab, wird der eine Wert kleiner, wenn der andere wächst.
    - Liegen sie überall verstreut, ist kein Zusammenhang zu erkennen.

    **Vorsicht:** Ein sichtbarer Zusammenhang beweist nicht, dass das eine das andere verursacht.
    """)
    return


@app.cell
def _(beispiel, plt, verkauf):
    _fig, _ax = plt.subplots()
    _ax.scatter(
        verkauf["Preis"],
        verkauf["Menge"],
        alpha=0.5,
    )
    _ax.set(
        title="Preis und Bestellmenge",
        xlabel="Preis pro Stück in Euro",
        ylabel="Menge pro Bestellung",
        yticks=range(1, 6),
    )
    beispiel(
        "Bestellen Kunden bei hohem Preis weniger?",
        "Nein, hier ist kein Zusammenhang zu erkennen: Jede Menge kommt bei niedrigen und hohen Preisen vor. `alpha` macht die Punkte durchscheinend.",
        'fig, ax = plt.subplots()\nax.scatter(\n    verkauf["Preis"],\n    verkauf["Menge"],\n    alpha=0.5,\n)\nax.set(\n    title="Preis und Bestellmenge",\n    xlabel="Preis pro Stück in Euro",\n    ylabel="Menge pro Bestellung",\n    yticks=range(1, 6),\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Je wärmer, desto voller?", "jetzt"),
        mo.md("""
    **Frage:** Kommen an warmen Tagen mehr Besucher?

    - Entscheide zuerst, welches Diagramm zu dieser Frage passt. Die Übersicht „Die Frage bestimmt das Diagramm“ hilft.
    - Zeichne es mit den Spalten `Temperatur` und `Besucher` und beschrifte es mit Einheiten
    - Beschreibe in einem Satz, was du siehst

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 3“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(freibad, loesung, plt):
    _fig, _ax = plt.subplots()
    _ax.scatter(
        freibad["Temperatur"],
        freibad["Besucher"],
    )
    _ax.set(
        title="Temperatur und Besucher",
        xlabel="Temperatur in °C",
        ylabel="Anzahl Besucher",
    )
    loesung(
        3,
        "Je wärmer, desto voller?",
        "Zwei Zahlen je Tag ergeben ein Streudiagramm. Je wärmer der Tag, desto mehr Besucher. Eine Ursache beweist das Bild nicht: Warme Tage sind oft auch sonnig.",
        'fig, ax = plt.subplots()\nax.scatter(\n    freibad["Temperatur"],\n    freibad["Besucher"],\n)\nax.set(\n    title="Temperatur und Besucher",\n    xlabel="Temperatur in °C",\n    ylabel="Anzahl Besucher",\n)\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Interaktive Diagramme mit Plotly

    Plotly-Diagramme reagieren auf die Maus: Beim Überfahren erscheinen genaue Werte, Bereiche lassen sich vergrößern und Gruppen in der Legende ausblenden.

    - `px.bar`, `px.line` und `px.scatter` erhalten die Tabelle und die **Namen** der Spalten.
    - `color="Region"` färbt nach einer Spalte.
    - Doppelklick in das Diagramm setzt den Ausschnitt zurück.

    Plotly braucht normale Spalten. `reset_index()` macht aus dem Ergebnis von `groupby` wieder eine Tabelle.
    """)
    return


@app.cell
def _(beispiel, px, verkauf):
    _region = verkauf.groupby("Region")["Umsatz"].sum()
    _region = _region.sort_values(ascending=False)
    _region = _region.reset_index()
    beispiel(
        "Dieselbe Auswertung mit Plotly",
        "Fahre mit der Maus über einen Balken: Region und Umsatz erscheinen.",
        'import plotly.express as px\n\nregion = verkauf.groupby("Region")["Umsatz"].sum()\nregion = region.sort_values(ascending=False)\nregion = region.reset_index()\n\npx.bar(\n    region,\n    x="Region",\n    y="Umsatz",\n    title="Umsatz nach Region",\n    labels={"Umsatz": "Umsatz in Euro"},\n    height=350,\n)',
        px.bar(
            _region,
            x="Region",
            y="Umsatz",
            title="Umsatz nach Region",
            labels={"Umsatz": "Umsatz in Euro"},
            height=350,
        ),
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(4, "Das Freibad zum Anklicken", "jetzt"),
        mo.md("""
    **Frage:** Welches Wetter war an den besonders vollen Tagen?

    - `fig_interaktiv`: ein Plotly-Balkendiagramm mit einem Balken je `Tag`, der Höhe `Besucher` und der Farbe `Wetter`
    - Gib dem Diagramm einen Titel
    - Fahre mit der Maus über die Balken und klicke in der Legende auf ein Wetter

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 4“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(freibad, loesung, px):
    loesung(
        4,
        "Das Freibad zum Anklicken",
        "`color=\"Wetter\"` färbt die Balken und erzeugt die Legende. Die vollsten Tage waren sonnig.",
        'px.bar(\n    freibad,\n    x="Tag",\n    y="Besucher",\n    color="Wetter",\n    title="Besucher im Freibad",\n    height=330,\n)',
        px.bar(
            freibad,
            x="Tag",
            y="Besucher",
            color="Wetter",
            title="Besucher im Freibad",
            height=330,
        ),
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo, verkauf):
    _regionen = ["Alle", *sorted(verkauf["Region"].unique())]
    _kategorien = ["Alle", *sorted(verkauf["Kategorie"].unique())]
    auswahl_region = mo.ui.dropdown(options=_regionen, value="Alle", label="Region")
    auswahl_kategorie = mo.ui.dropdown(options=_kategorien, value="Alle", label="Kategorie")
    return auswahl_kategorie, auswahl_region


@app.cell(hide_code=True)
def _(auswahl_kategorie, auswahl_region, mo, px, verkauf):
    _gefiltert = verkauf
    if auswahl_region.value != "Alle":
        _gefiltert = _gefiltert.loc[_gefiltert["Region"] == auswahl_region.value]
    if auswahl_kategorie.value != "Alle":
        _gefiltert = _gefiltert.loc[_gefiltert["Kategorie"] == auswahl_kategorie.value]

    _monate = _gefiltert.assign(Monat=_gefiltert["Datum"].dt.month)
    _umsatz = _monate.groupby("Monat")["Umsatz"].sum().reindex(range(1, 13), fill_value=0)
    _fig = px.bar(
        _umsatz.reset_index(),
        x="Monat",
        y="Umsatz",
        title=f"Umsatz je Monat · Region: {auswahl_region.value} · Kategorie: {auswahl_kategorie.value}",
        labels={"Umsatz": "Umsatz in Euro"},
        height=360,
    )
    _fig.update_xaxes(dtick=1)
    mo.vstack([
        mo.md("""
    ## Diagramm und Auswahl verbinden

    Die Auswahlfelder kennst du aus Kurstag 2. marimo filtert die Tabelle und zeichnet das Diagramm bei jeder Auswahl neu.
    """),
        mo.hstack([auswahl_region, auswahl_kategorie], justify="start", gap=2),
        mo.md(f"**{len(_gefiltert)} Bestellungen**"),
        _fig,
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Häufige Stolperstellen

    - Das Diagramm erscheint nicht: Steht `fig` in der letzten Zeile der Zelle?
    - marimo meldet, dass `fig` mehrfach vergeben ist: Jeder Name darf nur in einer Zelle stehen. Mit Unterstrich, also `_fig, _ax`, bleibt er in seiner Zelle.
    - Die Linie springt hin und her: Erst zusammenfassen und nach Zeit ordnen, dann zeichnen.
    - Balken ohne Nullpunkt übertreiben Unterschiede. Lass die Zahlenachse bei null beginnen.
    - Bei Matplotlib heißt es `ax.set(title=...)`, bei Plotly `px.bar(..., title=...)`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehmen wir mit

    - Die Frage bestimmt das Diagramm. Erst zusammenfassen, dann zeichnen.
    - Titel, Achsen und Einheiten gehören immer dazu.
    - Matplotlib gibt genaue Kontrolle, Pandas liefert schnelle Entwürfe, Seaborn hilft bei Verteilungen, Plotly reagiert auf die Maus.
    - Ein Zusammenhang im Bild ist noch keine Ursache.

    **Rückblick:** Welche Frage an deine eigenen Daten würdest du gern als Diagramm sehen?
    """)
    return


if __name__ == "__main__":
    app.run()
