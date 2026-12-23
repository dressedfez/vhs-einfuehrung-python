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

    def uebung_kopf(nummer, titel, art="uebung", gesamt=3):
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
    # Kurstag 4 · Mein Python-Arbeitsheft

    **Klassen · Vererbung · Module**

    Dieses Arbeitsheft begleitet die Folien. Lies die kurzen Erklärungen, führe die Beispiele aus und bearbeite die drei Übungen. Die Musterlösungen werden im Unterricht besprochen und stehen in der Folienpräsentation.

    ## So arbeitest du mit dem Notebook

    - Im Ordner `kurstag_04` starten: `uvx marimo edit kurstag_04_teilnehmende.py`.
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

    In Kurstag 3 hast du Funktionen geschrieben. Heute bündelst du Daten und passende Funktionen in eigenen **Klassen**, nutzt **Vererbung**, **Polymorphismus** und **Komposition** und verteilst Code auf **Module und Packages**. Zum Schluss liest du **Fehlermeldungen** und behebst Fehler selbst. Tiefe Vererbungsbeispiele sind Zusatzstoff.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Klassen und Objekte

    Eine **Klasse** beschreibt Daten und Verhalten. Ein erzeugtes Objekt ist eine **Instanz** dieser Klasse.

    ```python
    class Kurs:
        def __init__(self, titel):
            self.titel = titel
    ```

    `__init__` richtet eine neue Instanz ein. `self` bezeichnet die Instanz, mit der gerade gearbeitet wird.
    """),
        mo.center(mo.image(
            src=mo.notebook_dir() / "public/KlassendiagrammKurs.png",
            alt="UML-Klassendiagramm der Klasse Kurs mit den Attributen titel und plaetze und den Methoden __init__ und beschreibung, darunter das Objekt python_kurs als Instanz",
            width=560,
        )),
    ], gap=1)
    return


@app.cell
def _():
    class _Kurs:
        def __init__(self, titel, plaetze=12):
            self.titel = titel
            self.plaetze = plaetze

        def beschreibung(self):
            return f"{self.titel}: {self.plaetze} Plätze"

    _python_kurs = _Kurs("Python")
    (_python_kurs.titel, _python_kurs.beschreibung())
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Attribute und Methoden

    - **Attribute** speichern den Zustand eines Objekts, zum Beispiel `titel` und `plaetze`.
    - **Methoden** sind Funktionen, die zu einer Klasse gehören. Der erste Parameter `self` verweist auf die aktuelle Instanz.

    Ein Aufruf wie `kurs.anmelden("Mara")` entspricht intern einem Aufruf der Methode mit genau diesem Kursobjekt.
    """)
    return


@app.cell
def _():
    class _Kurs:
        def __init__(self, titel, max_plaetze=2):
            self.titel = titel
            self.max_plaetze = max_plaetze
            self.teilnehmende = []

        def anmelden(self, name):
            if len(self.teilnehmende) >= self.max_plaetze:
                return False
            self.teilnehmende.append(name)
            return True

    _kurs = _Kurs("Python")
    (_kurs.anmelden("Mara"), _kurs.teilnehmende)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Eine Klasse mit `__str__` lesbar machen

    `__str__` legt fest, welcher Text beim Anzeigen mit `print(...)` entsteht. Ohne diese Methode verwendet Python eine allgemeine Objektbeschreibung.

    Attribute mit einem einzelnen Unterstrich sind nach Konvention interne Details. Python verhindert den Zugriff darauf nicht.
    """)
    return


@app.cell
def _():
    class Person:
        def __init__(self, name):
            self._name = name

        def __str__(self):
            return f"Person: {self._name}"

    print(Person("Mara"))
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Einkaufswagen mit Budget"),
        mo.md("""
    Ein Einkaufswagen hat ein festes Budget. Die Artikel liegen wie beim Einkaufszettel aus Kurstag 2 in einem Dictionary: Name → Preis.

    Ergänze die Klasse `Einkaufswagen`:

    - `hinzufuegen(name, preis)` legt den Artikel in `artikel` ab, wenn das Budget dafür noch reicht, und gibt `True` zurück. Sonst bleibt der Wagen unverändert und die Methode gibt `False` zurück.
    - `restbudget()` gibt zurück, wie viel vom Budget noch übrig ist.

    Mit 10 € Budget passen Brot (2,50 €) und Käse (4,00 €) in den Wagen, Wein (8,00 €) nicht mehr. Danach sind noch 3,50 € übrig.
    """),
    ])
    return


@app.cell
def _():
    class Einkaufswagen:
        def __init__(self, budget):
            self.budget = budget
            self.artikel = {}

        def hinzufuegen(self, name, preis):
            return None  # Ergänze Prüfung, Ablegen und Rückgabewert.

        def restbudget(self):
            return None  # Berechne, wie viel vom Budget übrig ist.

    wagen = Einkaufswagen(10)
    wagen_antwort = (
        wagen.hinzufuegen("Brot", 2.5),
        wagen.hinzufuegen("Käse", 4.0),
        wagen.hinzufuegen("Wein", 8.0),
        wagen.restbudget(),
        wagen.artikel,
    )
    wagen_antwort
    return (wagen_antwort,)


@app.cell(hide_code=True)
def _(pruefhinweis, wagen_antwort):
    _offen = wagen_antwort == (None, None, None, None, {})
    _richtig = wagen_antwort == (
        True,
        True,
        False,
        3.5,
        {"Brot": 2.5, "Käse": 4.0},
    )
    pruefhinweis(
        None if _offen else _richtig,
        "Übung 1 · Einkaufswagen mit Budget",
        "Rechne zuerst aus, was schon im Wagen liegt, wie beim Summieren in Kurstag 2. Lege einen Artikel nur ab, wenn sein Preis noch ins Budget passt.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Vererbung und Polymorphismus

    Vererbung beschreibt eine **Ist-ein**-Beziehung: Ein Student ist eine Person. Die Unterklasse übernimmt Attribute und Methoden und kann sie erweitern.

    ```python
    class Student(Person):
        def __init__(self, name, nummer):
            super().__init__(name)
            self.nummer = nummer
    ```

    `super()` ruft Verhalten der Oberklasse auf.
    """),
        mo.center(mo.image(
            src=mo.notebook_dir() / "public/KlassendiagrammVererbung.png",
            alt="UML-Klassendiagramm: Student und Dozent erben von Person und überschreiben beschreibung; ein Kurs hat einen Dozenten als Kursleitung",
            width=760,
        )),
        mo.md("*Links: Student und Dozent sind Personen und überschreiben `beschreibung()` (Vererbung). Rechts: Ein Kurs hat einen Dozenten als Kursleitung (Komposition).*"),
    ], gap=1)
    return


@app.cell
def _():
    class _Tier:
        def __init__(self, name):
            self.name = name

        def laut_geben(self):
            return "Ein Tier macht ein Geräusch."

    class _Hund(_Tier):
        def laut_geben(self):
            return "Wuff!"

    class _Katze(_Tier):
        def laut_geben(self):
            return "Miau!"

    _tiere = [_Hund("Bello"), _Katze("Minka")]
    [tier.laut_geben() for tier in _tiere]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Polymorphismus und Duck Typing

    **Polymorphismus** heißt: Derselbe Methodenaufruf kann je nach Objekt ein anderes Verhalten haben.

    Bei **Duck Typing** zählt, welche Methoden ein Objekt bereitstellt. Es muss nicht von einer bestimmten Klasse erben.

    ```python
    def gib_alle_toene_aus(objekte):
        return [objekt.laut_geben() for objekt in objekte]
    ```
    """)
    return


@app.cell
def _():
    class _Hund:
        def laut_geben(self):
            return "Wuff!"

    class _Katze:
        def laut_geben(self):
            return "Miau!"

    class _Signal:
        def laut_geben(self):
            return "Pieps!"

    _tiere_und_signal = [_Hund(), _Katze(), _Signal()]
    [objekt.laut_geben() for objekt in _tiere_und_signal]
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Reisezeiten vergleichen"),
        mo.md("""
    Drei Wege führen zur Volkshochschule: mit dem Fahrrad, mit dem Bus oder zu Fuß.

    `Fahrrad` und `Bus` erben von `Verkehrsmittel`. Ergänze in beiden Klassen die Methode `dauer(km)`, die die Fahrzeit in Minuten zurückgibt:

    - Fahrrad: 4 Minuten pro Kilometer
    - Bus: 5 Minuten Wartezeit, dann 2 Minuten pro Kilometer

    `Fussweg` erbt nicht von `Verkehrsmittel`. Die Klasse bietet aber ebenfalls `dauer(km)` an und kann deshalb in derselben Liste stehen. Für 3 km soll `reisezeiten` die Liste `[12, 11, 36]` liefern.
    """),
    ])
    return


@app.cell
def _():
    class Verkehrsmittel:
        def dauer(self, km):
            return None  # Die Unterklassen legen die Dauer fest.

    class Fahrrad(Verkehrsmittel):
        def dauer(self, km):
            return None  # Ersetze None durch die Fahrzeit mit dem Fahrrad.

    class Bus(Verkehrsmittel):
        def dauer(self, km):
            return None  # Ersetze None durch die Fahrzeit mit dem Bus.

    class Fussweg:
        def dauer(self, km):
            return 12 * km

    def reisezeiten(wege, km):
        return [weg.dauer(km) for weg in wege]

    reise_antwort = reisezeiten([Fahrrad(), Bus(), Fussweg()], 3)
    reise_antwort
    return (reise_antwort,)


@app.cell(hide_code=True)
def _(pruefhinweis, reise_antwort):
    _offen = reise_antwort == [None, None, 36]
    _richtig = reise_antwort == [12, 11, 36]
    pruefhinweis(
        None if _offen else _richtig,
        "Übung 2 · Reisezeiten vergleichen",
        "Überschreibe `dauer(km)` in `Fahrrad` und in `Bus`. `reisezeiten` muss nicht prüfen, zu welcher Klasse ein Objekt gehört.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Komposition · ein Objekt enthält ein anderes

    Komposition beschreibt eine **Hat-ein**-Beziehung: Ein Kurs hat eine Kursleitung. Die Objekte bleiben eigenständig; der Kurs kann eine Aufgabe an die Kursleitung delegieren.

    Vererbung passt zu „ist ein“. Komposition passt zu „hat ein“.
    """)
    return


@app.cell
def _():
    class Dozent:
        def __init__(self, name):
            self.name = name

        def vorstellen(self):
            return f"Kursleitung: {self.name}"

    class _Kurs:
        def __init__(self, titel, dozent):
            self.titel = titel
            self.dozent = dozent

        def kursleitung_anzeigen(self):
            return self.dozent.vorstellen()

    _kurs = _Kurs("Python", Dozent("Sam"))
    _kurs.kursleitung_anzeigen()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Module und Packages

    Ein **Modul** ist eine Python-Datei. Ein **Package** ist ein Verzeichnis mit zusammengehörigen Modulen und einer `__init__.py`.

    ```text
    kursverwaltung/
    ├── __init__.py
    ├── personen.py
    ├── kurse.py
    └── verwaltung.py
    ```

    `__init__.py` legt mit fest, welche Namen über das Package importiert werden können.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Importieren

    ```python
    import math
    math.sqrt(81)

    from math import sqrt
    sqrt(81)

    import math as mathe
    mathe.pi
    ```

    Benenne genau, woher ein importierter Name kommt. `from modul import *` vermeiden, weil es unklar macht, welche Namen verwendet werden.
    """)
    return


@app.cell
def _():
    from simple_math_package import add, subtract

    (add(2, 3), subtract(10, 4))
    return


@app.cell
def _():
    from kursverwaltung import Kurs as _Kurs
    from kursverwaltung import Kursverwaltung as _Kursverwaltung
    from kursverwaltung import Student as _Student

    _kurs = _Kurs("Python für Einsteiger", max_teilnehmende=2)
    _mara = _Student("Mara", student_id=1)
    _verwaltung = _Kursverwaltung()
    _verwaltung.kurs_hinzufuegen(_kurs)
    _verwaltung.student_einschreiben(_mara, _kurs.titel)
    (_verwaltung.kurs_anzeigen(), _kurs.teilnehmende_namen())
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Fehlermeldungen lesen

    Eine Fehlermeldung heißt in Python **Traceback**. In marimo steht sie rot unter der Zelle. Lies sie **von unten nach oben**:

    ```text
    Traceback (most recent call last):
      File "kursprogramm.py", line 9, in <module>
        konto.einzahlen(50)
    TypeError: Konto.einzahlen() takes 1 positional argument but 2 were given
    ```

    1. **Letzte Zeile:** Fehlerart und Nachricht, hier `TypeError`.
    2. **Darüber:** die Zeile, in der der Fehler auftrat.
    3. **Weiter oben:** von wo diese Stelle aufgerufen wurde.

    Bei mehreren roten Zellen mit der **ersten** beginnen: Die anderen hängen oft nur von ihr ab.

    | Fehlerart | Bedeutung | Häufige Ursache |
    | --- | --- | --- |
    | `NameError` | Name ist unbekannt | Tippfehler, Zelle noch nicht ausgeführt |
    | `AttributeError` | Objekt hat dieses Attribut nicht | Tippfehler, `self.` vergessen |
    | `TypeError` | Aufruf passt nicht zur Funktion | `self` in der Methode vergessen, Argument fehlt |
    | `ModuleNotFoundError` | Modul nicht gefunden | Tippfehler, falscher Ordner |
    | `ImportError` | Name fehlt im Modul | Name nicht in `__init__.py` angeboten |
    """)
    return


@app.cell
def _():
    import traceback

    class _Kurs:
        def __init__(self, titel):
            self.titel = titel

    try:
        _meldung = f"Kein Fehler: {_Kurs('Python').tittel}"
    except AttributeError as _fehler:
        _meldung = traceback.format_exception_only(_fehler)[-1].strip()
    _meldung
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Die Zelle oben fängt den Fehler mit `try` und `except` ab und zeigt nur die Meldung. Ändere `tittel` in `titel`: Dann gibt es keinen Fehler mehr. Python hat den richtigen Namen schon vorgeschlagen: `Did you mean: 'titel'?`
    """)
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Fehler finden"),
        mo.md("""
    Die Klasse `Konto` enthält **zwei Fehler**. Die Zelle darunter ist deshalb zuerst rot. Das ist Absicht.

    1. Lies die letzte Zeile der Fehlermeldung: Welche Fehlerart ist es, welcher Name wird genannt?
    2. Behebe den Fehler und führe die Zelle erneut aus.
    3. Lies die nächste Meldung und behebe auch diesen Fehler.

    Am Ende soll `konto_antwort` den Wert `('Mara', 50)` haben. Solange die Zelle rot ist, wartet die Rückmeldung darunter.

    **Vertiefung:** Erzeuge absichtlich einen `NameError`, indem du `konto` falsch schreibst. Lies die Meldung und mache die Änderung rückgängig.
    """),
    ])
    return


@app.cell
def _():
    class Konto:
        def __init__(self, inhaber, stand=0):
            self.inhaber = inhaber
            self.stand = stand

        def einzahlen(betrag):
            self.stand = self.stand + betrag
            return self.stand

    konto = Konto("Mara")
    konto.einzahlen(50)
    konto_antwort = (konto.inhaber, konto.kontostand)
    konto_antwort
    return (konto_antwort,)


@app.cell(hide_code=True)
def _(konto_antwort, pruefhinweis):
    pruefhinweis(
        konto_antwort == ("Mara", 50),
        "Übung 3 · Fehler finden",
        "Beide Fehler sind behoben, wenn die Zelle ohne Meldung durchläuft und `('Mara', 50)` zeigt. Tipp: Eine Methode braucht `self` als ersten Parameter; das Attribut heißt so, wie es in `__init__` angelegt wurde.",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehme ich mit

    - Klassen verbinden benannte Daten mit passendem Verhalten.
    - Methoden können den Zustand eines Objekts verändern.
    - Vererbung bedeutet „ist ein“, Komposition bedeutet „hat ein“.
    - Duck Typing nutzt gemeinsames Verhalten, auch wenn Objekte nicht dieselbe Klasse haben.
    - Module und Packages halten Python-Code übersichtlich.
    - Fehlermeldungen von unten lesen: Fehlerart, Nachricht, dann die genannte Zeile.

    **Rückblick:** Welches Beispiel möchtest du noch einmal selbst verändern?
    """)
    return


if __name__ == "__main__":
    app.run()
