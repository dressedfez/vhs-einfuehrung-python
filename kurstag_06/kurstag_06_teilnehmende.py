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
    # Kurstag 6 · Mein Pandas-Arbeitsheft

    **Daten bereinigen · berechnen · vergleichen**

    Dieses Arbeitsheft begleitet die Folien. Lies die kurzen Erklärungen, führe die Beispiele aus und bearbeite die vier Übungen. Die Musterlösungen werden im Unterricht besprochen und stehen in der Folienpräsentation.

    ## So arbeitest du mit dem Notebook

    - Im Ordner `kurstag_06` starten: `uvx marimo edit --sandbox kurstag_06_teilnehmende.py`. `--sandbox` installiert Pandas automatisch mit.
    - Eine Codezelle mit **Shift+Enter** ausführen.
    - Erst überlegen, welche Zeilen und Spalten übrig bleiben, dann ausführen und vergleichen.
    - **Neutral:** Aufgabe noch offen · **Orange:** Hinweis beachten · **Grün:** Prüfung bestanden.
    - Die vorgegebenen Antwortvariablen in den Übungszellen beibehalten, damit die Rückmeldung sie findet.

    Zu zweit: Eine Person tippt, die andere erklärt. Regelmäßig wechseln. Deine Änderungen werden in dieser Datei gespeichert; für einen frischen Start vorher eine Kopie anlegen. Die Excel-Datei wird nur gelesen.
    """)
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
def _():
    import pandas as pd
    return (pd,)


@app.cell
def _(mo, pd):
    verkauf = pd.read_excel(mo.notebook_dir() / "online_shop_verkaufsdaten.xlsx", sheet_name="Verkaufsdaten")
    verkauf.head()
    return (verkauf,)


@app.cell
def _(verkauf):
    verkauf.isna().sum()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Fehlende Werte

    Pandas zeigt fehlende Werte als `NaN` oder `None`. Ein fehlender Wert heißt **unbekannt**, nicht null.

    - `isna().sum()` zählt fehlende Werte je Spalte.
    - `dropna(subset=["Menge"])` entfernt Zeilen, in denen die Menge fehlt.
    - `fillna("Unbekannt")` setzt einen Ersatzwert ein.

    Welche Behandlung passt, hängt von der Frage ab. Alle drei lassen die ursprüngliche Tabelle unverändert.

    In den Verkaufsdaten fehlt nichts. Deshalb üben wir zuerst mit einer kleinen lückenhaften Tabelle.
    """)
    return


@app.cell
def _(pd):
    bestellungen = pd.DataFrame({
        "Region": ["Dresden", "Leipzig", None, "Dresden", "Leipzig"],
        "Produkt": ["Buch", "Stift", "Buch", "Stift", "Buch"],
        "Menge": [2, 3, 1, None, 2],
        "Preis": [12.0, 2.5, 12.0, 2.5, 12.0],
    })
    bestellungen
    return (bestellungen,)


@app.cell
def _(bestellungen):
    bestellungen.isna().sum()
    return


@app.cell
def _(bestellungen):
    bestellungen.dropna(subset=["Menge"])
    return


@app.cell
def _(bestellungen):
    bestellungen.assign(Region=bestellungen["Region"].fillna("Unbekannt"))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Warum nicht einfach 0 einsetzen?

    `mean()` lässt fehlende Werte aus. Mit 0 behaupten wir, es sei nichts bestellt worden. Vergleiche die beiden Mittelwerte.
    """)
    return


@app.cell
def _(bestellungen):
    (bestellungen["Menge"].mean(), bestellungen["Menge"].fillna(0).mean())
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Lückenhafte Fahrtdaten"),
        mo.md("""
    Eine ausgedachte Fahrradvermietung hat sechs Fahrten gespeichert. Einige Angaben fehlen.

    - `fehlende_anzahl`: Anzahl der fehlenden Werte je Spalte
    - `mit_minuten`: nur Fahrten mit bekannter Dauer. Erwartet: 4 Zeilen
    - `mit_station`: alle sechs Fahrten, fehlende Station als `"Unbekannt"`

    `fahrten_roh` soll dabei unverändert bleiben. Führe zuerst die Zelle mit der Tabelle aus und ersetze dann `None`.
    """),
    ])
    return


@app.cell
def _(pd):
    fahrten_roh = pd.DataFrame({
        "Station": ["Altmarkt", "Neustadt", None, "Altmarkt", "Bahnhof", "Neustadt"],
        "Radtyp": ["Stadtrad", "E-Bike", "Stadtrad", "E-Bike", "Stadtrad", "Stadtrad"],
        "Kilometer": [3.0, 8.0, 2.0, 6.0, 4.0, 5.0],
        "Minuten": [15, 24, 10, None, 20, None],
    })
    fahrten_roh
    return (fahrten_roh,)


@app.cell
def _(mo):
    fehlende_anzahl = None  # Zähle hier die fehlenden Werte je Spalte.
    mit_minuten = None  # Behalte hier nur Fahrten mit bekannter Dauer.
    mit_station = None  # Kennzeichne hier die fehlende Station.
    mo.vstack([fehlende_anzahl, mit_minuten, mit_station])
    return fehlende_anzahl, mit_minuten, mit_station


@app.cell(hide_code=True)
def _(fahrten_roh, fehlende_anzahl, mit_minuten, mit_station, pd, pruefhinweis):
    _offen = fehlende_anzahl is None and mit_minuten is None and mit_station is None
    _anzahl_ok = isinstance(fehlende_anzahl, pd.Series) and fehlende_anzahl.to_dict() == {
        "Station": 1, "Radtyp": 0, "Kilometer": 0, "Minuten": 2
    }
    _minuten_ok = isinstance(mit_minuten, pd.DataFrame) and list(
        mit_minuten["Kilometer"]
    ) == [3.0, 8.0, 2.0, 4.0]
    _station_ok = isinstance(mit_station, pd.DataFrame) and list(mit_station["Station"]) == [
        "Altmarkt", "Neustadt", "Unbekannt", "Altmarkt", "Bahnhof", "Neustadt"
    ]
    _unveraendert = fahrten_roh["Station"].isna().sum() == 1
    pruefhinweis(
        None if _offen else bool(_anzahl_ok and _minuten_ok and _station_ok and _unveraendert),
        "Übung 1 · Lückenhafte Fahrtdaten",
        "Bei `mit_minuten` zählt nur die Spalte `Minuten`; die Fahrt ohne Station soll bleiben. `mit_station` ist eine ganze Tabelle, nicht nur eine Spalte. Wurde `fahrten_roh` verändert, führe die Zelle mit der Tabelle neu aus.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Neue Spalten berechnen

    Links steht der neue Spaltenname, rechts der Ausdruck. Pandas rechnet ihn für alle Zeilen aus, ohne `for`-Schleife. Mit `copy()` oder `assign` bleibt die geladene Tabelle unverändert.
    """),
        mo.hstack([
            mo.image(src=mo.notebook_dir() / "public/05_newcolumn_1.svg", alt="Grafik zur Berechnung einer neuen Spalte aus einer vorhandenen", width=420),
            mo.image(src=mo.notebook_dir() / "public/05_newcolumn_2.svg", alt="Grafik zur Berechnung einer neuen Spalte aus mehreren vorhandenen", width=420),
        ], justify="center", gap=2),
        mo.md("*Eine neue Spalte kann aus einer oder mehreren Spalten entstehen.*"),
    ], gap=1)
    return


@app.cell
def _(verkauf):
    _kopie = verkauf.copy()
    _kopie["Netto"] = (_kopie["Umsatz"] / 1.19).round(2)  # Annahme: 19 % Mehrwertsteuer enthalten
    _kopie[["Produkt", "Umsatz", "Netto"]].head()
    return


@app.cell
def _(verkauf):
    _geprueft = verkauf.assign(Nachgerechnet=(verkauf["Preis"] * verkauf["Menge"]).round(2))
    _geprueft[["Preis", "Menge", "Umsatz", "Nachgerechnet"]].head()
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Wie schnell waren die Räder?"),
        mo.md("""
    Ab jetzt arbeiten wir mit `fahrten`: acht vollständige Fahrten der Fahrradvermietung.

    - `mit_tempo`: Kopie von `fahrten` mit der neuen Spalte `Tempo_kmh`, dem Durchschnittstempo in km/h
    - Die erste Fahrt mit 3 km in 15 Minuten ergibt `12.0`

    Führe zuerst die Zelle mit der Tabelle aus und ersetze dann `None`.
    """),
    ])
    return


@app.cell
def _(pd):
    fahrten = pd.DataFrame({
        "Station": ["Altmarkt", "Neustadt", "Bahnhof", "Altmarkt", "Bahnhof", "Neustadt", "Altmarkt", "Neustadt"],
        "Radtyp": ["Stadtrad", "E-Bike", "Stadtrad", "E-Bike", "Stadtrad", "Stadtrad", "Stadtrad", "E-Bike"],
        "Kilometer": [3.0, 8.0, 2.0, 6.0, 4.0, 5.0, 4.5, 10.0],
        "Minuten": [15, 24, 10, 18, 20, 30, 18, 25],
    })
    fahrten
    return (fahrten,)


@app.cell
def _():
    mit_tempo = None  # Erstelle hier die Tabelle mit der neuen Spalte.
    mit_tempo
    return (mit_tempo,)


@app.cell(hide_code=True)
def _(fahrten, mit_tempo, pd, pruefhinweis):
    _soll = [12.0, 20.0, 12.0, 20.0, 12.0, 10.0, 15.0, 24.0]
    _richtig = (
        isinstance(mit_tempo, pd.DataFrame)
        and "Tempo_kmh" in mit_tempo
        and list(mit_tempo["Tempo_kmh"].round(1)) == _soll
        and "Tempo_kmh" not in fahrten
    )
    pruefhinweis(
        None if mit_tempo is None else _richtig,
        "Übung 2 · Wie schnell waren die Räder?",
        "Überlege zuerst, wie viele Kilometer pro Minute gefahren wurden. Eine Stunde hat 60 Minuten. `fahrten` selbst soll keine neue Spalte bekommen; falls doch, führe die Zelle mit der Tabelle neu aus.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Zusammenfassen mit Aggregationen

    `sum`, `mean`, `min`, `max` und `count` machen aus vielen Werten eine Kennzahl. `agg` berechnet mehrere auf einmal.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/06_aggregate.svg", alt="Grafik zur Zusammenfassung vieler Werte durch Aggregationen", width=520)),
        mo.md("*Viele Einzelwerte werden zu einer Kennzahl.*"),
    ], gap=1)
    return


@app.cell
def _(verkauf):
    verkauf[["Umsatz", "Menge"]].agg(["sum", "mean", "min", "max"]).round(2)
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
def _(verkauf):
    verkauf.groupby("Kategorie")["Umsatz"].sum().sort_values(ascending=False).round(2)
    return


@app.cell
def _(verkauf):
    verkauf.groupby(["Region", "Kategorie"])["Umsatz"].mean().round(2).head(8)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Häufigkeiten zählen

    `value_counts()` zählt, wie oft jeder Wert in einer Spalte vorkommt, und sortiert von häufig nach selten. `groupby(...).size()` liefert dieselben Anzahlen, sortiert nach dem Gruppennamen.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/06_valuecounts.svg", alt="Grafik zum Zählen von Häufigkeiten mit value_counts", width=520)),
        mo.md("*Jeder Wert wird gezählt.*"),
    ], gap=1)
    return


@app.cell
def _(verkauf):
    verkauf["Zahlungsmethode"].value_counts()
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Räder und Stationen vergleichen"),
        mo.md("""
    Arbeite wieder mit `fahrten`.

    - `km_pro_radtyp`: gefahrene Kilometer je `Radtyp`. Erwartet: E-Bike 24.0, Stadtrad 18.5
    - `fahrten_pro_station`: Anzahl der Fahrten je `Station`. Erwartet: Altmarkt 3, Neustadt 3, Bahnhof 2

    Ersetze `None` und führe die Zelle aus.
    """),
    ])
    return


@app.cell
def _(mo):
    km_pro_radtyp = None  # Fasse hier die Kilometer je Radtyp zusammen.
    fahrten_pro_station = None  # Zähle hier die Fahrten je Station.
    mo.vstack([km_pro_radtyp, fahrten_pro_station])
    return fahrten_pro_station, km_pro_radtyp


@app.cell(hide_code=True)
def _(fahrten_pro_station, km_pro_radtyp, pd, pruefhinweis):
    def _werte(antwort):
        """Series oder einspaltigen DataFrame in ein Dictionary umwandeln."""
        if isinstance(antwort, pd.DataFrame) and antwort.shape[1] == 1:
            antwort = antwort.iloc[:, 0]
        return antwort.to_dict() if isinstance(antwort, pd.Series) else None

    _offen = km_pro_radtyp is None and fahrten_pro_station is None
    _richtig = _werte(km_pro_radtyp) == {"E-Bike": 24.0, "Stadtrad": 18.5} and _werte(
        fahrten_pro_station
    ) == {"Altmarkt": 3, "Neustadt": 3, "Bahnhof": 2}
    pruefhinweis(
        None if _offen else _richtig,
        "Übung 3 · Räder und Stationen vergleichen",
        "Überlege jeweils: Welche Spalte bildet die Gruppen, und musst du Werte addieren oder Zeilen zählen?",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## `pivot` und `pivot_table`

    - `pivot` stellt eine Tabelle nur um. Jede Kombination aus Zeile und Spalte darf **nur einmal** vorkommen, sonst gibt es einen `ValueError`.
    - `pivot_table` fasst mehrere Werte je Kombination mit `aggfunc` zusammen. `fill_value=0` füllt Kombinationen, die nicht vorkommen.
    """),
        mo.hstack([
            mo.image(src=mo.notebook_dir() / "public/07_pivot.svg", alt="Grafik zum Umstellen einer Tabelle mit pivot", width=420),
            mo.image(src=mo.notebook_dir() / "public/07_pivot_table.svg", alt="Grafik zur Zusammenfassung mit pivot_table", width=420),
        ], justify="center", gap=2),
        mo.md("*Links wird nur umgestellt, rechts zusätzlich zusammengefasst.*"),
    ], gap=1)
    return


@app.cell
def _(pd):
    _tage = pd.DataFrame({
        "Tag": ["Mo", "Mo", "Di", "Di"],
        "Region": ["Nord", "Süd", "Nord", "Süd"],
        "Bestellungen": [4, 3, 5, 2],
    })
    _tage.pivot(index="Tag", columns="Region", values="Bestellungen")
    return


@app.cell
def _(pd, verkauf):
    pd.pivot_table(
        verkauf,
        index="Region",
        columns="Kategorie",
        values="Umsatz",
        aggfunc="sum",
        fill_value=0,
    ).round(0)
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(4, "Kilometer auf einen Blick"),
        mo.md("""
    Vergleiche mit `fahrten`, wie viele Kilometer je Station und Radtyp gefahren wurden.

    - `km_tabelle`: Stationen als Zeilen, Radtypen als Spalten, summierte Kilometer als Werte
    - Am Bahnhof wurde kein E-Bike ausgeliehen. Dort soll `0` stehen.

    Ersetze `None` und führe die Zelle aus.
    """),
    ])
    return


@app.cell
def _():
    km_tabelle = None  # Erstelle hier die Pivot-Tabelle.
    km_tabelle
    return (km_tabelle,)


@app.cell(hide_code=True)
def _(km_tabelle, pd, pruefhinweis):
    _soll = {
        "E-Bike": {"Altmarkt": 6.0, "Bahnhof": 0.0, "Neustadt": 18.0},
        "Stadtrad": {"Altmarkt": 7.5, "Bahnhof": 6.0, "Neustadt": 5.0},
    }
    _richtig = isinstance(km_tabelle, pd.DataFrame) and km_tabelle.to_dict() == _soll
    pruefhinweis(
        None if km_tabelle is None else _richtig,
        "Übung 4 · Kilometer auf einen Blick",
        "Beantworte zuerst: Was steht in den Zeilen, was in den Spalten, welche Werte kommen hinein, und wie werden sie zusammengefasst? Steht irgendwo `NaN`, fehlt noch der Ersatzwert.",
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
    ## Eigene Fragen an die Verkaufsdaten · Zusatzteil

    - Welche fünf Produkte haben den höchsten Gesamtumsatz?
    - Wie hoch ist der durchschnittliche Umsatz je Region?
    - Was ändert sich in der Pivot-Tabelle, wenn du `sum` durch `mean` ersetzt?
    """)
    return


@app.cell
def _(verkauf):
    # Platz für deine eigenen Fragen
    verkauf.head()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehme ich mit

    - Fehlende Werte sind unbekannt. Entfernen oder ersetzen ist eine bewusste Entscheidung.
    - Neue Spalten entstehen aus Ausdrücken für die ganze Tabelle.
    - `groupby` berechnet Kennzahlen je Gruppe, `value_counts` zählt Häufigkeiten.

    **Rückblick:** Was kann `pivot_table`, das `pivot` nicht kann?
    """)
    return


if __name__ == "__main__":
    app.run()
