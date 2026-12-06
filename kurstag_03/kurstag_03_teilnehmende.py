# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo",
# ]
# ///

# Zellenausdrücke und Rückgaben gehören zum marimo-Notebook-Format.
# ruff: noqa: B018, PLR1711, UP003, PLR0133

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
    # Kurstag 3 · Mein Python-Arbeitsheft

    **Funktionen · `lambda` · `map` und `filter`**

    Dieses Arbeitsheft begleitet die Folien. Lies die kurzen Erklärungen, führe die Beispiele aus und bearbeite die zwei Übungen. Die Musterlösungen werden im Unterricht besprochen und stehen in der Folienpräsentation.

    ## So arbeitest du mit dem Notebook

    - Im Ordner `kurstag_03` starten: `uvx marimo edit kurstag_03_teilnehmende.py`.
    - Eine Codezelle mit **Shift+Enter** ausführen.
    - Erst vermuten, dann ausführen, dann das Ergebnis erklären.
    - **Neutral:** Aufgabe noch offen · **Orange:** Hinweis beachten · **Grün:** Prüfung bestanden.
    - Die vorgegebenen Antwortvariablen in den Übungszellen beibehalten, damit die Rückmeldung sie findet.

    Zu zweit: Eine Person tippt, die andere erklärt. Regelmäßig wechseln. Deine Änderungen werden in dieser Datei gespeichert; für einen frischen Start vorher eine Kopie anlegen.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Unser Weg heute

    Funktionen, Parameter, Standardwerte und Rückgabewerte, danach `lambda`, `map` und `filter`. Innere Funktionen und `reduce` sind Zusatzstoff.

    **Nächstes Mal in Kurstag 4:** Klassen, Vererbung, Module und Packages.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Funktionen

    Eine Funktion bündelt Anweisungen unter einem Namen. Mit Parametern erhält sie Eingaben; `return` gibt ein Ergebnis zurück.

    ```python
    def verdopple(zahl):
        return zahl * 2

    verdopple(5)
    ```

    `def` definiert die Funktion. Der eingerückte Block gehört zur Funktion. Der Aufruf `verdopple(5)` führt sie aus.
    """)
    return


@app.cell
def _():
    def begruesse(name):
        return f"Hallo, {name}!"

    begruesse("Mara")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Parameter, Argumente und Rückgabewerte

    **Parameter** sind die Namen in der Definition. **Argumente** sind die Werte beim Aufruf.

    ```python
    def voller_name(vorname, nachname):  # vorname und nachname sind Parameter
        return f"{vorname} {nachname}"

    voller_name("Ada", "Lovelace")  # Ergebnis: "Ada Lovelace"
    voller_name("Lovelace", "Ada")  # vertauscht: "Lovelace Ada"
    ```

    `print(...)` zeigt etwas an. `return` übergibt einen Wert, mit dem der aufrufende Code weiterarbeiten kann. Ohne `return` ist der Rückgabewert `None`.
    """)
    return


@app.cell
def _():
    def _voller_name(vorname, nachname):
        return f"{vorname} {nachname}"

    (_voller_name("Ada", "Lovelace"), _voller_name("Lovelace", "Ada"))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Standardwerte

    Ein Standardwert wird verwendet, wenn beim Aufruf kein anderes Argument angegeben ist.

    ```python
    def begruesse(name, text="Guten Tag"):
        return f"{text}, {name}!"

    begruesse("Mara")
    begruesse("Mara", text="Hallo")
    begruesse(text="Hallo", name="Mara")  # Reihenfolge bei Keyword-Argumenten ist frei
    ```

    **Keyword-Argumente** nennen den Parameter beim Aufruf. So ist die Zuordnung klar und die Reihenfolge frei: `text="Hallo", name="Mara"` ergibt ebenfalls `Hallo, Mara!`.
    """)
    return


@app.cell
def _():
    def min_max(werte):
        return min(werte), max(werte)

    kleinster, groesster = min_max([7, 2, 9, 4])
    (kleinster, groesster)
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Eintritt berechnen"),
        mo.md("""
    Ein Museum verlangt 8 € Eintritt für Erwachsene und 5 € für Kinder.

    Schreibe `eintrittspreis(erwachsene, kinder=0)`. Die Funktion soll den Gesamtpreis zurückgeben.

    - Zwei Erwachsene: `eintrittspreis(2)` ergibt `16`.
    - Zwei Erwachsene und drei Kinder: `eintrittspreis(2, kinder=3)` ergibt `31`.

    Ersetze `None` durch die Berechnung und führe die Zelle aus.
    """),
    ])
    return


@app.cell
def _():
    def eintrittspreis(erwachsene, kinder=0):
        return None  # Ersetze None durch die Berechnung des Gesamtpreises.

    eintritt_antwort = (
        eintrittspreis(2),
        eintrittspreis(2, kinder=3),
    )
    eintritt_antwort
    return (eintritt_antwort,)


@app.cell(hide_code=True)
def _(eintritt_antwort, pruefhinweis):
    _offen = eintritt_antwort == (None, None)
    _richtig = eintritt_antwort == (16, 31)
    pruefhinweis(
        None if _offen else _richtig,
        "Übung 1 · Eintritt berechnen",
        "Berechne für jede Gruppe Anzahl mal Preis und addiere beides. Wenn beim Aufruf keine Kinder angegeben sind, gilt der Standardwert `0`.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Lokale Namen und innere Funktionen · Zusatzteil

    Namen, die innerhalb einer Funktion entstehen, sind dort lokal. Sie halten Zwischenschritte von anderen Programmteilen getrennt.

    Eine Funktion kann eine Hilfsfunktion enthalten. Das passt, wenn die Hilfsfunktion nur an dieser Stelle gebraucht wird.
    """)
    return


@app.cell
def _():
    def mittelwert(werte):
        def total(zahlen):
            return sum(zahlen)

        return total(werte) / len(werte)

    mittelwert([2, 4, 6])
    return


@app.cell
def _():
    def transformiere(texte, funktion):
        return [funktion(text) for text in texte]

    (transformiere(["anna", "ben"], str.title), transformiere(["anna", "ben"], str.upper))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Lambda-Funktionen

    `lambda` erzeugt eine kurze Funktion aus einem einzelnen Ausdruck:

    ```python
    lambda parameter: ausdruck
    ```

    Lambda ist praktisch, wenn eine kurze Funktion direkt übergeben wird. Bei mehreren Schritten ist eine mit `def` benannte Funktion leichter zu lesen.
    """)
    return


@app.cell
def _():
    quadriere = lambda zahl: zahl**2
    quadriere(5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## `map` und `filter`

    - `map(funktion, folge)` wendet die Funktion auf jedes Element an.
    - `filter(pruefung, folge)` behält die Elemente, für die die Prüfung `True` ergibt.

    Beide geben einen Iterator zurück. Mit `list(...)` kannst du alle Ergebnisse anzeigen.
    """)
    return


@app.cell
def _():
    _namen = ["anna", "ben", "carla"]
    list(map(str.title, _namen))
    return


@app.cell
def _():
    _punkte = [12, 5, 18, 9, 20]
    list(filter(lambda punkt: punkt >= 10, _punkte))
    return


@app.cell
def _():
    _punkte = [12, 5, 18, 9, 20]
    [punkt for punkt in _punkte if punkt >= 10]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Eine Listen-Abstraktion kann Filtern und Umwandeln verbinden:

    ```python
    namen = ["frank", "egon", "karl"]
    [name.title() for name in namen if "a" in name]
    ```

    Wähle die Schreibweise, die die Absicht der Aufgabe am klarsten zeigt.
    """)
    return


@app.cell
def _():
    _namen = ["frank", "egon", "karl"]
    list(map(str.title, filter(lambda name: "a" in name, _namen)))
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Warme Tage umrechnen"),
        mo.md("""
    Eine Woche lang wurde mittags die Temperatur in °C gemessen: `[18, 25, 12, 30, 20]`.

    - Wähle mit `filter` die warmen Tage aus, also alle ab 20 °C. Erwartet: `[25, 30, 20]`
    - Rechne die warmen Tage mit `map` in Fahrenheit um. Die Formel lautet `c * 9 / 5 + 32`. Erwartet: `[77.0, 86.0, 68.0]`

    Ergänze `warm` und `fahrenheit` in der Codezelle.
    """),
    ])
    return


@app.cell
def _():
    _temperaturen = [18, 25, 12, 30, 20]
    warm = None  # Wähle hier die Tage ab 20 °C aus.
    fahrenheit = None  # Rechne hier die warmen Tage in Fahrenheit um.
    temperatur_antwort = (warm, fahrenheit)
    temperatur_antwort
    return (temperatur_antwort,)


@app.cell(hide_code=True)
def _(pruefhinweis, temperatur_antwort):
    _offen = temperatur_antwort == (None, None)
    _richtig = temperatur_antwort == ([25, 30, 20], [77.0, 86.0, 68.0])
    pruefhinweis(
        None if _offen else _richtig,
        "Übung 2 · Warme Tage umrechnen",
        "Beide Funktionen brauchen eine kleine Funktion, zum Beispiel ein `lambda`: bei `filter` eine Ja/Nein-Frage, bei `map` die Umrechnung. Mit `list(...)` wird das Ergebnis sichtbar.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## `reduce` · Zusatzteil

    `functools.reduce` fasst eine Folge schrittweise zu einem Wert zusammen. Eine Funktion verbindet jeweils das Zwischenergebnis mit dem nächsten Element.

    ```python
    from functools import reduce

    reduce(lambda bisher, zahl: bisher + zahl, [1, 2, 3], 0)
    ```

    Für Summen ist `sum(...)` in Python meist die klarere Wahl. Für Produkte gibt es `math.prod(...)`.
    """)
    return


@app.cell
def _():
    from functools import reduce

    reduce(lambda bisher, zahl: bisher * zahl, [2, 3, 4], 1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehme ich mit

    - Funktionen benennen Aufgaben und geben Ergebnisse mit `return` weiter.
    - Standardwerte machen Parameter optional.
    - `lambda`, `map` und `filter` helfen beim Weitergeben und Anwenden kurzer Funktionen.

    **Rückblick:** Welches Beispiel möchtest du noch einmal selbst verändern?
    """)
    return


if __name__ == "__main__":
    app.run()
