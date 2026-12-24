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
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    def pruefhinweis(status, aufgabe, hinweis):
        if status is None:
            return mo.callout(
                mo.md(f"**Noch offen · {aufgabe}**\n\n{hinweis}"),
                kind="neutral",
            )
        if status:
            return mo.callout(
                mo.md(f"**✓ Richtig · {aufgabe}**\n\n{hinweis}"),
                kind="success",
            )
        return mo.callout(
            mo.md(f"**Noch nicht ganz · {aufgabe}**\n\n{hinweis}"),
            kind="warn",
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
            f'background:{hintergrund};padding:.7rem 1rem;margin:0 0 .6rem;text-align:left">'
            f'<span style="display:inline-block;background:{farbe};color:#fff;font-weight:800;'
            f'font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;padding:.15rem .6rem;'
            f'border-radius:4px">{marke}</span>'
            f'<div style="margin:.35rem 0 0;color:#082f5b;font-size:1.6rem;font-weight:700;'
            f'line-height:1.2">{titel}</div></div>'
        )
    return pruefhinweis, uebung_kopf


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Kurstag 7 · Mein Arbeitsheft zur Datenvisualisierung

    **Frage · Diagramm · Aussage**

    Dieses Arbeitsheft begleitet die Folien. Lies die kurzen Erklärungen, führe die Beispiele aus und bearbeite die vier Übungen. Die Musterlösungen werden im Unterricht besprochen und stehen in der Folienpräsentation.

    ## So arbeitest du mit dem Notebook

    - Im Ordner `kurstag_07` starten: `uvx marimo edit --sandbox kurstag_07_teilnehmende.py`. `--sandbox` installiert die benötigten Pakete automatisch mit.
    - Eine Codezelle mit **Shift+Enter** ausführen.
    - Erst überlegen, wie das Diagramm aussehen müsste, dann ausführen und vergleichen.
    - **Neutral:** Aufgabe noch offen · **Orange:** Hinweis beachten · **Grün:** Prüfung bestanden.
    - Die vorgegebenen Namen in den Übungszellen beibehalten, damit die Rückmeldung sie findet.

    Zu zweit: Eine Person tippt, die andere erklärt. Regelmäßig wechseln. Deine Änderungen werden in dieser Datei gespeichert; für einen frischen Start vorher eine Kopie anlegen. Die Excel-Datei wird nur gelesen.
    """)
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
def _():
    import matplotlib.pyplot as plt
    import pandas as pd
    import plotly.express as px
    import seaborn as sns

    # Einheitliche Größe, Beschriftungen passen immer ins Bild
    plt.rc("figure", figsize=(5, 3.6))
    plt.rc("figure.constrained_layout", use=True)
    return pd, plt, px, sns


@app.cell
def _(mo, pd):
    verkauf = pd.read_excel(
        mo.notebook_dir() / "data/online_shop_verkaufsdaten.xlsx", sheet_name="Verkaufsdaten"
    )
    verkauf["Datum"] = pd.to_datetime(verkauf["Datum"])
    verkauf.head()
    return (verkauf,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Ein erster Blick auf die Verkaufsdaten

    Jeder Punkt ist eine Bestellung. Pandas zeichnet die ganze Tabelle mit einem Befehl. **Beobachte:** Was fällt sofort auf? Was lässt sich so kaum erkennen?
    """)
    return


@app.cell
def _(verkauf):
    verkauf.plot(
        kind="scatter",
        x="Datum",
        y="Umsatz",
        alpha=0.5,
        rot=45,
        title="Alle Bestellungen im Jahr 2024",
        xlabel="Datum",
        ylabel="Umsatz in Euro",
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

    **Warum steht in den Beispielen `_fig` und `_ax`?** In marimo darf jeder Name nur in einer Zelle vergeben werden. Mit einem Unterstrich am Anfang gilt der Name nur in seiner Zelle und darf in der nächsten wieder vorkommen.
    """)
    return


@app.cell
def _(plt):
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
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Umsatz im Jahresverlauf

    Erst zusammenfassen, dann zeichnen: `dt.month` holt den Monat aus dem Datum, `groupby` addiert die Umsätze je Monat.
    """)
    return


@app.cell
def _(verkauf):
    _monate = verkauf.assign(Monat=verkauf["Datum"].dt.month)
    umsatz_monat = _monate.groupby("Monat")["Umsatz"].sum()
    umsatz_monat.round(2)
    return (umsatz_monat,)


@app.cell
def _(plt, umsatz_monat):
    _fig, _ax = plt.subplots()
    _ax.plot(umsatz_monat.index, umsatz_monat, marker="o")
    _ax.set(
        title="Umsatz je Monat im Jahr 2024",
        xlabel="Monat",
        ylabel="Umsatz in Euro",
        xticks=range(1, 13),
        ylim=(0, 35000),
    )
    _fig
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
        uebung_kopf(1, "Zwei Wochen im Freibad"),
        mo.md("""
    Ein ausgedachtes Freibad hat an 14 Tagen im Juli gezählt. Die Tabelle `freibad` hat die Spalten `Tag`, `Wetter`, `Temperatur` und `Besucher`.

    **Frage:** Wie haben sich die Besucherzahlen entwickelt?

    - Zeichne eine Linie: `Tag` auf der x-Achse, `Besucher` auf der y-Achse
    - Ergänze einen Titel und beide Achsenbeschriftungen

    Führe zuerst die Zelle mit der Tabelle aus. Ergänze dann die beiden Kommentare in der Übungszelle.
    """),
    ])
    return


@app.cell
def _(pd):
    freibad = pd.DataFrame({
        "Tag": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
        "Wetter": [
            "sonnig", "sonnig", "wolkig", "Regen", "wolkig", "sonnig", "sonnig",
            "sonnig", "Regen", "Regen", "wolkig", "sonnig", "sonnig", "wolkig",
        ],
        "Temperatur": [27, 29, 24, 18, 22, 28, 31, 33, 20, 17, 23, 26, 30, 25],
        "Besucher": [420, 480, 260, 60, 210, 450, 590, 640, 90, 30, 230, 360, 560, 300],
    })
    freibad
    return (freibad,)


@app.cell
def _(plt):
    fig_verlauf, ax_verlauf = plt.subplots()
    # Zeichne hier die Linie mit ax_verlauf.plot(...).
    # Ergänze hier Titel und Achsenbeschriftungen mit ax_verlauf.set(...).
    fig_verlauf
    return ax_verlauf, fig_verlauf


@app.cell(hide_code=True)
def _(ax_verlauf, freibad, pruefhinweis):
    _linien = ax_verlauf.get_lines()
    _beschriftet = bool(ax_verlauf.get_title() and ax_verlauf.get_xlabel() and ax_verlauf.get_ylabel())
    _linie_ok = (
        len(_linien) == 1
        and list(_linien[0].get_xdata()) == list(freibad["Tag"])
        and list(_linien[0].get_ydata()) == list(freibad["Besucher"])
    )
    pruefhinweis(
        None if not _linien and not ax_verlauf.has_data() and not _beschriftet else _linie_ok and _beschriftet,
        "Übung 1 · Zwei Wochen im Freibad",
        "Gib `ax_verlauf.plot` zuerst die Werte für die x-Achse, dann die für die y-Achse. Titel, `xlabel` und `ylabel` müssen alle drei gesetzt sein.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Gruppen mit Balken vergleichen

    `bar` zeichnet senkrechte, `barh` waagerechte Balken. `sort_values` ordnet sie, damit die Reihenfolge sofort zu erkennen ist.
    """)
    return


@app.cell
def _(plt, verkauf):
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
    _fig
    return


@app.cell
def _(plt, verkauf):
    _umsatz = verkauf.groupby("Kategorie")["Umsatz"].sum()
    _umsatz = _umsatz.sort_values()

    _fig, _ax = plt.subplots()
    _ax.barh(_umsatz.index, _umsatz)
    _ax.set(
        title="Umsatz nach Kategorie",
        xlabel="Umsatz in Euro",
    )
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Schneller Entwurf mit Pandas

    Pandas kann Ergebnisse direkt zeichnen und benutzt dafür Matplotlib. Mit `ax=_ax` landet das Diagramm auf unserer Zeichenfläche.
    """)
    return


@app.cell
def _(plt, verkauf):
    _anzahl = verkauf["Zahlungsmethode"].value_counts()

    _fig, _ax = plt.subplots()
    _anzahl.plot(kind="barh", ax=_ax)
    _ax.set(
        title="Bestellungen nach Zahlungsmethode",
        xlabel="Anzahl Bestellungen",
        ylabel="",
    )
    _fig
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Sonne, Wolken oder Regen?"),
        mo.md("""
    Arbeite wieder mit `freibad`.

    **Frage:** Bei welchem Wetter kommen im Durchschnitt die meisten Besucher?

    - `besucher_wetter`: mittlere Besucherzahl je `Wetter`. Erwartet: sonnig 500, wolkig 250, Regen 60
    - Zeichne daraus ein Balkendiagramm mit Titel und Achsenbeschriftungen

    Ersetze `None` und ergänze die beiden Kommentare.
    """),
    ])
    return


@app.cell
def _(plt):
    besucher_wetter = None  # Berechne hier den Mittelwert je Wetter.

    fig_wetter, ax_wetter = plt.subplots()
    # Zeichne hier die Balken mit ax_wetter.bar(...).
    # Ergänze hier Titel und Achsenbeschriftungen mit ax_wetter.set(...).
    fig_wetter
    return ax_wetter, besucher_wetter, fig_wetter


@app.cell(hide_code=True)
def _(ax_wetter, besucher_wetter, pd, pruefhinweis):
    _werte = besucher_wetter
    if isinstance(_werte, pd.DataFrame) and _werte.shape[1] == 1:
        _werte = _werte.iloc[:, 0]
    _werte_ok = isinstance(_werte, pd.Series) and _werte.round(1).to_dict() == {
        "Regen": 60.0, "sonnig": 500.0, "wolkig": 250.0
    }
    # Senkrechte Balken stehen in der Höhe, waagerechte in der Breite.
    _balken = ax_wetter.patches
    _balken_ok = sorted([60.0, 250.0, 500.0]) in (
        sorted(round(float(b.get_height()), 1) for b in _balken),
        sorted(round(float(b.get_width()), 1) for b in _balken),
    )
    _beschriftet = bool(ax_wetter.get_title() and ax_wetter.get_xlabel() and ax_wetter.get_ylabel())
    pruefhinweis(
        None if besucher_wetter is None and not _balken else _werte_ok and _balken_ok and _beschriftet,
        "Übung 2 · Sonne, Wolken oder Regen?",
        "Prüfe der Reihe nach: Stimmen die drei Mittelwerte? Gibt es drei Balken? Sind Titel und beide Achsen beschriftet? Die Namen der Gruppen stehen in `besucher_wetter.index`.",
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
def _(plt, verkauf):
    _fig, _ax = plt.subplots()
    _ax.hist(verkauf["Umsatz"], bins=20, edgecolor="white")
    _ax.set(
        title="Umsatz je Bestellung",
        xlabel="Umsatz in Euro",
        ylabel="Anzahl Bestellungen",
    )
    _fig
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
def _(plt, sns, verkauf):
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
    _fig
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
def _(plt, verkauf):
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
    _fig
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Je wärmer, desto voller?"),
        mo.md("""
    Arbeite wieder mit `freibad`.

    **Frage:** Kommen an warmen Tagen mehr Besucher?

    - Entscheide zuerst, welches Diagramm zu dieser Frage passt. Die Übersicht „Die Frage bestimmt das Diagramm“ hilft.
    - Zeichne es mit den Spalten `Temperatur` und `Besucher` und beschrifte es mit Einheiten
    - Beschreibe in einem Satz, was du siehst
    """),
    ])
    return


@app.cell
def _(plt):
    fig_waerme, ax_waerme = plt.subplots()
    # Zeichne hier das passende Diagramm.
    # Ergänze hier Titel und Achsenbeschriftungen mit ax_waerme.set(...).
    fig_waerme
    return ax_waerme, fig_waerme


@app.cell(hide_code=True)
def _(ax_waerme, freibad, pruefhinweis):
    _punkte = [(float(p[0]), float(p[1])) for sammlung in ax_waerme.collections for p in sammlung.get_offsets()]
    _punkte_ok = sorted(_punkte) == sorted(zip(freibad["Temperatur"], freibad["Besucher"]))
    _beschriftet = bool(ax_waerme.get_title() and ax_waerme.get_xlabel() and ax_waerme.get_ylabel())
    pruefhinweis(
        None if not ax_waerme.has_data() and not _beschriftet else _punkte_ok and _beschriftet,
        "Übung 3 · Je wärmer, desto voller?",
        "Du vergleichst zwei Zahlen je Tag. Welches Diagramm zeigt für jede Tabellenzeile einen Punkt? Die Temperatur gehört auf die x-Achse. Titel und beide Achsen brauchen eine Beschriftung.",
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
def _(px, verkauf):
    _region = verkauf.groupby("Region")["Umsatz"].sum()
    _region = _region.sort_values(ascending=False)
    _region = _region.reset_index()

    px.bar(
        _region,
        x="Region",
        y="Umsatz",
        title="Umsatz nach Region",
        labels={"Umsatz": "Umsatz in Euro"},
        height=350,
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(4, "Das Freibad zum Anklicken"),
        mo.md("""
    Arbeite wieder mit `freibad`.

    **Frage:** Welches Wetter war an den besonders vollen Tagen?

    - `fig_interaktiv`: ein Plotly-Balkendiagramm mit einem Balken je `Tag`, der Höhe `Besucher` und der Farbe `Wetter`
    - Gib dem Diagramm einen Titel
    - Fahre mit der Maus über die Balken und klicke in der Legende auf ein Wetter

    Ersetze `None` und führe die Zelle aus.
    """),
    ])
    return


@app.cell
def _():
    fig_interaktiv = None  # Erstelle hier das Balkendiagramm mit px.bar(...).
    fig_interaktiv
    return (fig_interaktiv,)


@app.cell(hide_code=True)
def _(fig_interaktiv, freibad, pruefhinweis):
    _spuren = list(getattr(fig_interaktiv, "data", []))
    _balken_je_wetter = {
        s.name: sorted(zip(map(int, s.x), map(int, s.y))) for s in _spuren if s.type == "bar"
    }
    _soll = {
        wetter: sorted(zip(gruppe["Tag"], gruppe["Besucher"]))
        for wetter, gruppe in freibad.groupby("Wetter")
    }
    _titel = bool(_spuren and fig_interaktiv.layout.title.text)
    pruefhinweis(
        None if fig_interaktiv is None else _balken_je_wetter == _soll and _titel,
        "Übung 4 · Das Freibad zum Anklicken",
        "`px.bar` erhält zuerst die Tabelle, dann `x`, `y` und `color` mit den Spaltennamen in Anführungszeichen. Hat das Diagramm auch einen `title`?",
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

    Wähle eine Region und eine Kategorie. marimo filtert die Tabelle und zeichnet das Diagramm neu. **Beobachte:** Wann bleiben nur noch wenige Bestellungen übrig? Was bedeutet das für deine Aussage?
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
    ## Datenprojekt · Zusatzteil

    Beantworte allein oder zu zweit eine eigene Frage an die Verkaufsdaten.

    1. **Frage wählen**, zum Beispiel: Welche fünf Produkte bringen den höchsten Umsatz? Wie verändert sich der Umsatz einer Kategorie über die Monate? Welche Region hat die meisten Bestellungen?
    2. **Zusammenfassen:** Welche Spalten brauchst du? Hilft `groupby` oder `value_counts`?
    3. **Zeichnen:** Welches Diagramm passt zur Frage? Beschrifte Titel, Achsen und Einheiten.
    4. **Aussage:** Beschreibe in einem Satz, was das Diagramm zeigt, und nenne eine Einschränkung.
    """)
    return


@app.cell
def _(verkauf):
    # Platz für dein Datenprojekt
    verkauf.head()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehme ich mit

    - Die Frage bestimmt das Diagramm. Erst zusammenfassen, dann zeichnen.
    - Titel, Achsen und Einheiten gehören immer dazu.
    - Matplotlib gibt genaue Kontrolle, Pandas liefert schnelle Entwürfe, Seaborn hilft bei Verteilungen, Plotly reagiert auf die Maus.
    - Ein Zusammenhang im Bild ist noch keine Ursache.

    **Rückblick:** Welche Frage an deine eigenen Daten würdest du gern als Diagramm sehen?
    """)
    return


if __name__ == "__main__":
    app.run()
