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


@app.cell
def _(mo):
    mo.md("""
    # Kurstag 3 · Mein Python-Arbeitsheft

    **Funktionen · Klassen · Module**

    Dieses Arbeitsheft begleitet die Folien. Lies die kurzen Erklärungen, führe die Beispiele aus und bearbeite die vier Basisübungen. Die Musterlösungen werden im Unterricht besprochen und stehen in der Folienpräsentation.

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
    ## Unser Weg heute · zwei Termine

    **Termin 3:** Funktionen, Argumente, Rückgabewerte, `lambda`, `map` und `filter`.

    **Termin 4:** Klassen, Komposition, Module und Packages. `reduce` und tiefe Vererbung bleiben Zusatzstoff.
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
    mo.vstack([
        mo.md("""
    ## Termin 4 · Klassen und Objekte

    Eine **Klasse** beschreibt Daten und Verhalten. Ein erzeugtes Objekt ist eine **Instanz** dieser Klasse.

    ```python
    class Kurs:
        def __init__(self, titel):
            self.titel = titel
    ```

    `__init__` richtet eine neue Instanz ein. `self` bezeichnet die Instanz, mit der gerade gearbeitet wird.
    """),
        mo.center(mo.image(
            src="public/Klassendiagramm.png",
            alt="UML-Diagramm einer Klasse Buchstabe mit Eigenschaften und Methoden",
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
        uebung_kopf(3, "Einkaufswagen mit Budget"),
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
        "Übung 3 · Einkaufswagen mit Budget",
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
            src="public/KlassendiagrammVererbung.png",
            alt="UML-Diagramm mit Vererbung von Student und Professor zu Person sowie einer Adresse als Bestandteil",
            width=640,
        )),
        mo.md("*Links: Student und Professor sind Personen. Rechts: Eine Person lebt in einer Adresse — eine Hat-ein-Beziehung.*"),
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
        uebung_kopf(4, "Reisezeiten vergleichen"),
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
        "Übung 4 · Reisezeiten vergleichen",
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
    ## Das nehme ich mit

    - Funktionen benennen Aufgaben und geben Ergebnisse mit `return` weiter.
    - `lambda`, `map` und `filter` helfen beim Weitergeben und Anwenden kurzer Funktionen.
    - Klassen verbinden benannte Daten mit passendem Verhalten.
    - Vererbung bedeutet „ist ein“, Komposition bedeutet „hat ein“.
    - Duck Typing nutzt gemeinsames Verhalten, auch wenn Objekte nicht dieselbe Klasse haben.
    - Module und Packages halten Python-Code übersichtlich.

    **Rückblick:** Welches Beispiel möchtest du noch einmal selbst verändern?
    """)
    return


if __name__ == "__main__":
    app.run()
