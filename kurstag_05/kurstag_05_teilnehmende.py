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
    # Kurstag 5 · Mein Pandas-Arbeitsheft

    **Tabellen laden · prüfen · auswählen · filtern**

    Dieses Arbeitsheft begleitet die Folien. Lies die kurzen Erklärungen, führe die Beispiele aus und bearbeite die zwei Übungen. Die Musterlösungen werden im Unterricht besprochen und stehen in der Folienpräsentation.

    ## So arbeitest du mit dem Notebook

    - Im Ordner `kurstag_05` starten: `uvx marimo edit --sandbox kurstag_05_teilnehmende.py`. `--sandbox` installiert Pandas automatisch mit.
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

    Tabellen laden und prüfen, Spalten und Zeilen auswählen, mit Bedingungen filtern. Zum Schluss steuern wir die Auswahl mit interaktiven Elementen.

    **Leitfrage:** Welche Bestellungen passen zu unserer Frage?

    **Nächstes Mal in Kurstag 6:** fehlende Werte, neue Spalten, Gruppen und Pivot-Tabellen.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Series und DataFrame

    Eine **Series** ist eine einzelne Spalte mit Index und Werten. Ein **DataFrame** ist eine Tabelle aus mehreren benannten Series.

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
def _():
    import pandas as pd
    return (pd,)


@app.cell
def _(pd):
    pd.Series([12, 18, 15], index=["Mo", "Di", "Mi"], name="Besuche")
    return


@app.cell
def _(pd):
    pd.DataFrame({"Kurs": ["Python", "Excel"], "Teilnehmende": [12, 16]})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Tabellen aus Dateien lesen

    ```python
    pd.read_csv("verkauf.csv")
    pd.read_excel("verkauf.xlsx", sheet_name="Tabelle1")
    ```

    Der Dateiname ist relativ zu dem Ordner, in dem das Notebook gestartet wurde. In unserer Tabelle ist jede Zeile eine Bestellung in einem Online-Shop.
    """)
    return


@app.cell
def _(mo, pd):
    verkauf = pd.read_excel(mo.notebook_dir() / "online_shop_verkaufsdaten.xlsx", sheet_name="Verkaufsdaten")
    verkauf.head()
    return (verkauf,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Erst die Daten prüfen

    - `shape` nennt die Anzahl der Zeilen und Spalten.
    - `head()` und `tail()` zeigen die ersten und letzten Zeilen.
    - `info()` nennt Spalten, Datentypen und vorhandene Werte. `object` bedeutet hier Text.
    - `describe()` fasst Zahlenspalten zusammen.

    Fehlen Werte? Welche Spalte hat einen anderen Typ, als du erwartet hättest?
    """)
    return


@app.cell
def _(verkauf):
    verkauf.info()
    return


@app.cell
def _(verkauf):
    verkauf[["Preis", "Menge", "Umsatz"]].describe().round(2)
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
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/03_subset_columns.svg", alt="Grafik zur Auswahl bestimmter Spalten eines DataFrames", width=560)),
        mo.md("*Die Auswahl behält alle Zeilen, aber nur bestimmte Spalten.*"),
    ], gap=1)
    return


@app.cell
def _(verkauf):
    verkauf[["Produkt", "Umsatz"]].head()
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
def _(verkauf):
    verkauf.loc[0:4, ["Produkt", "Umsatz"]]
    return


@app.cell
def _(verkauf):
    verkauf.iloc[0:5, [1, 5]]
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Wandertouren ansehen"),
        mo.md("""
    Die Tabelle `touren` enthält sechs ausgedachte Wandertouren.

    - `uebersicht`: alle Touren, nur die Spalten `Tour` und `Stunden`
    - `erste_drei`: nur die ersten drei Touren, mit den Spalten `Tour` und `Strecke_km`

    Führe zuerst die Zelle mit der Tabelle aus. Ersetze dann in der Zelle darunter `None`.
    """),
    ])
    return


@app.cell
def _(pd):
    touren = pd.DataFrame({
        "Tour": ["Talrunde", "Felsenweg", "Seeblick", "Waldpfad", "Gipfeltour", "Mühlenweg"],
        "Strecke_km": [6.5, 12.0, 8.0, 4.5, 15.5, 9.0],
        "Stunden": [2.0, 4.5, 2.5, 1.5, 6.0, 3.0],
        "Schwierigkeit": ["leicht", "schwer", "leicht", "leicht", "schwer", "mittel"],
    })
    touren
    return (touren,)


@app.cell
def _(mo):
    uebersicht = None  # Wähle hier zwei Spalten aus.
    erste_drei = None  # Wähle hier drei Zeilen und zwei Spalten aus.
    mo.vstack([uebersicht, erste_drei])
    return erste_drei, uebersicht


@app.cell(hide_code=True)
def _(erste_drei, pd, pruefhinweis, touren, uebersicht):
    def _gleich(antwort, spalten, namen):
        return (
            isinstance(antwort, pd.DataFrame)
            and list(antwort.columns) == spalten
            and list(antwort["Tour"]) == namen
        )

    _offen = uebersicht is None and erste_drei is None
    _richtig = _gleich(uebersicht, ["Tour", "Stunden"], list(touren["Tour"])) and _gleich(
        erste_drei, ["Tour", "Strecke_km"], ["Talrunde", "Felsenweg", "Seeblick"]
    )
    pruefhinweis(
        None if _offen else _richtig,
        "Übung 1 · Wandertouren ansehen",
        "Mehrere Spalten stehen in einer Liste. Zähle bei `erste_drei` nach, wie viele Zeilen du bekommst: `loc` und `iloc` behandeln das Ende eines Bereichs unterschiedlich.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Zeilen mit einer Bedingung filtern

    Ein Vergleich ergibt für jede Zeile `True` oder `False`. Diese **Maske** wählt die passenden Zeilen aus. Das kennst du von `filter` aus Kurstag 3.

    ```python
    maske = verkauf["Umsatz"] > 500
    verkauf.loc[maske]
    ```
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/03_subset_rows.svg", alt="Grafik zum Filtern passender Zeilen eines DataFrames", width=560)),
        mo.md("*Nur Zeilen mit True bleiben übrig.*"),
    ], gap=1)
    return


@app.cell
def _(verkauf):
    _maske = verkauf["Umsatz"] > 500
    verkauf.loc[_maske, ["Produkt", "Region", "Umsatz"]].head()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Mehrere Bedingungen verbinden

    - `&` bedeutet **und**, `|` bedeutet **oder**, `~` bedeutet **nicht**.
    - Jede Bedingung steht in Klammern.
    - `isin` prüft, ob ein Wert in einer Liste vorkommt.

    Die Wörter `and`, `or` und `not` funktionieren mit einer ganzen Series nicht.
    """),
        mo.center(mo.image(src=mo.notebook_dir() / "public/03_subset_columns_rows.svg", alt="Grafik zur gemeinsamen Auswahl von Zeilen und Spalten", width=560)),
        mo.md("*Zeilen filtern und Spalten wählen lassen sich verbinden.*"),
    ], gap=1)
    return


@app.cell
def _(verkauf):
    verkauf.loc[
        (verkauf["Region"] == "Hamburg") & (verkauf["Umsatz"] > 500),
        ["Produkt", "Kategorie", "Umsatz"],
    ].head()
    return


@app.cell
def _(verkauf):
    verkauf.loc[verkauf["Region"].isin(["Dresden", "Leipzig"]), ["Produkt", "Region"]].head()
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Passende Touren finden"),
        mo.md("""
    Arbeite wieder mit `touren` und gib jeweils nur die Spalten `Tour` und `Stunden` zurück.

    - `kurz_und_leicht`: leichte Touren mit höchstens 7 km. Erwartet: Talrunde, Waldpfad
    - `mittel_oder_kurz`: Touren, die mittelschwer sind oder weniger als 2 Stunden dauern. Erwartet: Waldpfad, Mühlenweg

    Ersetze `None` und führe die Zelle aus.
    """),
    ])
    return


@app.cell
def _(mo):
    kurz_und_leicht = None  # Beide Bedingungen müssen zutreffen.
    mittel_oder_kurz = None  # Eine der beiden Bedingungen genügt.
    mo.vstack([kurz_und_leicht, mittel_oder_kurz])
    return kurz_und_leicht, mittel_oder_kurz


@app.cell(hide_code=True)
def _(kurz_und_leicht, mittel_oder_kurz, pd, pruefhinweis):
    def _gleich(antwort, namen):
        return (
            isinstance(antwort, pd.DataFrame)
            and list(antwort.columns) == ["Tour", "Stunden"]
            and list(antwort["Tour"]) == namen
        )

    _offen = kurz_und_leicht is None and mittel_oder_kurz is None
    _richtig = _gleich(kurz_und_leicht, ["Talrunde", "Waldpfad"]) and _gleich(
        mittel_oder_kurz, ["Waldpfad", "Mühlenweg"]
    )
    pruefhinweis(
        None if _offen else _richtig,
        "Übung 2 · Passende Touren finden",
        "Formuliere jede Bedingung zuerst als Frage an eine einzelne Zeile. Kommt eine Fehlermeldung, prüfe die Klammern um jede Bedingung.",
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

    `index=False` verhindert, dass der Zeilenindex als zusätzliche Spalte in der Datei landet. Ohne Dateinamen gibt `to_csv` den Text zurück, statt eine Datei zu schreiben.
    """)
    return


@app.cell
def _(verkauf):
    print(verkauf[["Produkt", "Region", "Umsatz"]].head(3).to_csv(index=False))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Eigene Fragen an die Verkaufsdaten · Zusatzteil

    - Wie viele Bestellungen wurden mit PayPal bezahlt?
    - Welche Bestellungen haben eine Menge von 5 und kommen nicht aus München?
    - Welche Bestellung brachte den höchsten Umsatz? Probiere `sort_values("Umsatz")`.
    """)
    return


@app.cell
def _(verkauf):
    # Platz für deine eigenen Fragen
    verkauf.tail()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehme ich mit

    - `shape`, `head`, `info` und `describe` helfen, eine Tabelle zuerst zu prüfen.
    - `loc` wählt nach Labels, `iloc` nach Positionen.
    - Masken filtern Zeilen; `&`, `|` und `~` verbinden Bedingungen.

    **Rückblick:** Wann ist `iloc` praktisch, und wann sind Spaltennamen mit `loc` sicherer?
    """)
    return


if __name__ == "__main__":
    app.run()
