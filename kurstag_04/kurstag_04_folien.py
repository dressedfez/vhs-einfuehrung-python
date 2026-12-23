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
app = marimo.App(
    width="medium",
    layout_file="layouts/kurstag_04_folien.slides.json",
    css_file="layouts/folien.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    import pprint as _pprint

    def folientext(erklaerung, code, ergebnis, aufrufe, untereinander=False):
        """Mit aufrufe stehen neben (oder unter) dem Code die Aufrufe mit Ergebnissen."""
        if aufrufe is None:
            ausgabe = _pprint.pformat(
                ergebnis, width=88, compact=True, sort_dicts=False
            )
            return mo.md(
                f"{erklaerung}\n\n"
                f"**Python-Code**\n\n```python\n{code}\n```\n\n"
                f"**Ergebnis**\n\n```text\n{ausgabe}\n```"
            )
        grenze = 24 if untereinander else 8
        breite = max(
            (len(a) for a, *wert in aufrufe if wert and len(repr(wert[0])) <= grenze),
            default=0,
        )
        zeilen = []
        for aufruf, *wert in aufrufe:
            if not wert:
                zeilen.append(aufruf)
            elif len(repr(wert[0])) > grenze:
                zeilen += [aufruf, f"# {wert[0]!r}"]
            else:
                zeilen.append(f"{aufruf:<{breite}}  # {wert[0]!r}")
        aufruftext = "\n".join(zeilen)
        spalten = "1fr" if untereinander else "auto auto"
        links = mo.md(f"**Python-Code**\n\n```python\n{code}\n```")
        rechts = mo.md(f"**Aufrufe und Ergebnisse**\n\n```python\n{aufruftext}\n```")
        return mo.Html(
            f"{mo.md(erklaerung).text}"
            "<style>.vhs-aufrufe .codehilite, .vhs-aufrufe .codehilite pre "
            "{ font-size: 1.12rem; }</style>"
            '<div class="vhs-aufrufe" style="display:grid;'
            f'grid-template-columns:{spalten};gap:1.2rem;align-items:start">'
            f"<div>{links.text}</div><div>{rechts.text}</div></div>"
        )

    def beispiel(
        titel, erklaerung, code, ergebnis=None, aufrufe=None, untereinander=False
    ):
        return folientext(
            f"## {titel}\n\n{erklaerung}", code, ergebnis, aufrufe, untereinander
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
            f'background:{hintergrund};padding:.9rem 1.2rem;margin:0 0 .8rem;text-align:left">'
            f'<span style="display:inline-block;background:{farbe};color:#fff;font-weight:800;'
            f'font-size:1.05rem;letter-spacing:.12em;text-transform:uppercase;padding:.15rem .6rem;'
            f'border-radius:4px">{marke}</span>'
            f'<div style="margin:.35rem 0 0;color:#082f5b;font-size:2.3rem;font-weight:700;'
            f'line-height:1.2">{titel}</div></div>'
        )

    def loesung(
        nummer, titel, erklaerung, code, ergebnis=None, aufrufe=None, untereinander=False
    ):
        return mo.vstack([
            uebung_kopf(nummer, titel, "loesung"),
            folientext(erklaerung, code, ergebnis, aufrufe, untereinander),
        ])

    return beispiel, loesung, uebung_kopf


@app.cell(hide_code=True)
def _(mo):
    from base64 import b64encode as _b64encode

    _logo_data = _b64encode((mo.notebook_dir() / "public/vhs-dresden-logo.png").read_bytes()).decode("ascii")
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
        <h1 class="vhs-kursstart-title">Kurstag 4<span>Klassen und Module</span></h1>
        <p class="vhs-kursstart-summary">Daten und Verhalten in eigenen Klassen bündeln und Code in Modulen und Packages ordnen.</p>
        <div class="vhs-kursstart-motto">Verstehen <b>·</b> Ausprobieren <b>·</b> Selbst strukturieren</div>
      </div>
      <div class="vhs-kursstart-art" aria-hidden="true"><div class="vhs-kursstart-core">Py</div><i class="vhs-kursstart-dot one"></i><i class="vhs-kursstart-dot two"></i><i class="vhs-kursstart-dot three"></i><i class="vhs-kursstart-dot four"></i><i class="vhs-kursstart-dot five"></i></div>
    </section>
    """
    mo.Html(_cover_html.replace("__VHS_LOGO__", _logo_data))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Unser Weg heute

    In Kurstag 3 haben wir Funktionen geschrieben. Heute bündeln wir Daten und passende Funktionen in **Klassen**.

    Danach: Vererbung, Polymorphismus und Komposition, dann **Module und Packages**. Zum Schluss lernen wir, **Fehlermeldungen zu lesen**. Tiefe Vererbungsbeispiele sind Zusatzstoff.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Gemeinsam am Rechner

    - Zu zweit: Eine Person tippt, die andere erklärt und prüft.
    - Nach jeder Übung die Rollen wechseln.
    - Erst vermuten, dann ausführen, dann das Ergebnis erklären.
    - Bei einem Fehler die erste rote Zelle lesen und dort beginnen.

    **Schon Erfahrung?** Bearbeite die Zusatzteile und erkläre, wann eine einfachere Lösung besser lesbar wäre.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das Notebook öffnen

    Im Terminal im Ordner `kurstag_04`:

    ```sh
    uvx marimo run kurstag_04_folien.py
    ```

    Für Live-Coding und die Folienansicht:

    ```sh
    uvx marimo edit kurstag_04_folien.py
    ```

    Mit den Pfeiltasten blättern. **C** öffnet den Code der aktuellen Zelle; **Shift+Enter** führt sie aus.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Klassen und Objekte

    Eine **Klasse** beschreibt, welche Daten und welches Verhalten ihre Objekte haben. Ein erzeugtes Objekt heißt **Instanz**.

    /// note | Vergleich
    Die Klasse ist der Bauplan; eine Instanz ist ein konkretes Ding nach diesem Bauplan.
    ///

    Für viele zusammengehörige Werte ist ein Tupel eine einfache, feste Struktur. Wenn Werte Namen und Verhalten brauchen, passt eine Klasse besser.
    """)
    return


@app.cell
def _(beispiel):
    person = ("Mara", "mara@example.org", "Python")
    beispiel(
        "Tupel oder Klasse?",
        "Im Tupel muss die Bedeutung von Position 0, 1 und 2 bekannt sein. Eine Klasse kann Felder beim Namen zugänglich machen.",
        'person = ("Mara", "mara@example.org", "Python")\nperson[0]',
        person[0],
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Eine Klasse definieren

    Das UML-Diagramm zeigt eine Klasse mit ihrem Namen, ihren Eigenschaften und ihren Methoden. In Python bündeln `class`, `__init__` und `self` diese Teile.

    ```python
    class Kurs:
        def __init__(self, titel):
            self.titel = titel
    ```

    `__init__` richtet eine neue Instanz ein. `self` bezeichnet genau diese Instanz.
    """),
        mo.center(mo.image(
            src=mo.notebook_dir() / "public/KlassendiagrammKurs.png",
            alt="UML-Klassendiagramm der Klasse Kurs mit den Attributen titel und plaetze und den Methoden __init__ und beschreibung, darunter das Objekt python_kurs als Instanz",
            width=560,
        )),
    ], gap=1)
    return


@app.cell
def _(beispiel):
    class _Kurs:
        def __init__(self, titel, plaetze):
            self.titel = titel
            self.plaetze = plaetze

        def beschreibung(self):
            return f"{self.titel}: {self.plaetze} Plätze"

    _python_kurs = _Kurs("Python", 12)
    beispiel(
        "Eine Instanz erzeugen",
        "`python_kurs` ist eine Instanz der Klasse `Kurs`. Die Methode verwendet die Attribute dieses Objekts.",
        'python_kurs = Kurs("Python", 12)\npython_kurs.beschreibung()',
        _python_kurs.beschreibung(),
    )
    return


@app.cell
def _(beispiel):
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

    _python_kurs = _Kurs("Python")
    beispiel(
        "Methoden ändern den Zustand",
        "Die Methode `anmelden` verändert die Liste der Teilnehmenden und gibt zurück, ob die Anmeldung gelungen ist. Der dritte Platz fehlt.",
        "class Kurs:\n    def __init__(self, titel, max_plaetze=2):\n        self.titel = titel\n        self.max_plaetze = max_plaetze\n        self.teilnehmende = []\n\n    def anmelden(self, name):\n        if len(self.teilnehmende) >= self.max_plaetze:\n            return False\n        self.teilnehmende.append(name)\n        return True",
        aufrufe=[
            ('kurs = Kurs("Python")',),
            ('kurs.anmelden("Mara")', _python_kurs.anmelden("Mara")),
            ('kurs.anmelden("Timo")', _python_kurs.anmelden("Timo")),
            ('kurs.anmelden("Noah")', _python_kurs.anmelden("Noah")),
            ("kurs.teilnehmende", _python_kurs.teilnehmende),
        ],
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Daten kapseln

    Python erzwingt keine privaten Attribute wie manche andere Sprachen.

    - `name`: öffentlich verwendbar
    - `_name`: Konvention für ein internes Detail
    - `__name`: Python benennt das Attribut intern um. Das erschwert den Zugriff von außen, verhindert ihn aber nicht.

    Ein Unterstrich ist ein Hinweis an andere Programmierende. Verwende ein internes Attribut nur, wenn es für die Aufgabe nötig ist.
    """)
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Einkaufswagen mit Budget", "jetzt"),
        mo.md("""
    Ergänze die Klasse `Einkaufswagen` mit 10 € Budget:

    - `hinzufuegen(name, preis)` legt den Artikel nur ab, wenn das Budget reicht, und gibt `True` oder `False` zurück.
    - `restbudget()` gibt den Rest zurück.

    Brot (2,50 €) und Käse (4,00 €) passen, Wein (8,00 €) nicht. Übrig bleiben 3,50 €.

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 1“ bearbeiten, ca. 15 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung):
    class _Einkaufswagen:
        def __init__(self, budget):
            self.budget = budget
            self.artikel = {}

        def hinzufuegen(self, name, preis):
            if preis > self.restbudget():
                return False
            self.artikel[name] = preis
            return True

        def restbudget(self):
            return self.budget - sum(self.artikel.values())

    _wagen = _Einkaufswagen(10)
    loesung(
        1,
        "Einkaufswagen mit Budget",
        "`restbudget()` rechnet aus dem Dictionary aus, was noch frei ist. `hinzufuegen` nutzt diese Methode und verändert den Wagen nur, wenn der Preis passt.",
        "def hinzufuegen(self, name, preis):\n    if preis > self.restbudget():\n        return False\n    self.artikel[name] = preis\n    return True\n\ndef restbudget(self):\n    return self.budget - sum(self.artikel.values())",
        aufrufe=[
            ("wagen = Einkaufswagen(10)",),
            ('wagen.hinzufuegen("Brot", 2.5)', _wagen.hinzufuegen("Brot", 2.5)),
            ('wagen.hinzufuegen("Käse", 4.0)', _wagen.hinzufuegen("Käse", 4.0)),
            ('wagen.hinzufuegen("Wein", 8.0)', _wagen.hinzufuegen("Wein", 8.0)),
            ("wagen.restbudget()", _wagen.restbudget()),
            ("wagen.artikel", _wagen.artikel),
        ],
    )
    return


@app.cell
def _(beispiel):
    class _Person:
        def __init__(self, name):
            self.name = name

    class _Student(_Person):
        def __init__(self, name, matrikelnummer):
            super().__init__(name)
            self.matrikelnummer = matrikelnummer

    _student = _Student("Mara", 47)
    beispiel(
        "Vererbung und super()",
        "`Student` erbt von `Person`. `super().__init__` übernimmt das Einrichten des gemeinsamen Attributs `name`.",
        'class Person:\n    def __init__(self, name):\n        self.name = name\n\nclass Student(Person):\n    def __init__(self, name, matrikelnummer):\n        super().__init__(name)\n        self.matrikelnummer = matrikelnummer\nstudent = Student("Mara", 47)\nf"Student: {student.name} (Nr. {student.matrikelnummer})"',
        f"Student: {_student.name} (Nr. {_student.matrikelnummer})",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Methoden überschreiben

    Eine Unterklasse kann eine geerbte Methode mit demselben Namen neu definieren. Dann gilt für diese Instanz die speziellere Variante.

    Nutze Vererbung für eine klare **Ist-ein**-Beziehung, zum Beispiel: Ein Student ist eine Person.
    """)
    return


@app.cell
def _(beispiel):
    class Form:
        def flaeche(self):
            return 0

    class Rechteck(Form):
        def __init__(self, breite, hoehe):
            self.breite = breite
            self.hoehe = hoehe

        def flaeche(self):
            return self.breite * self.hoehe

    rechteck = Rechteck(4, 3)
    beispiel(
        "Eine Methode anpassen",
        "`Rechteck` erbt von `Form` und liefert seine eigene Berechnung für `flaeche`.",
        "class Form:\n    def flaeche(self):\n        return 0\n\nclass Rechteck(Form):\n    def __init__(self, breite, hoehe):\n        self.breite = breite\n        self.hoehe = hoehe\n\n    def flaeche(self):\n        return self.breite * self.hoehe",
        aufrufe=[
            ("rechteck = Rechteck(4, 3)",),
            ("rechteck.flaeche()", rechteck.flaeche()),
        ],
    )
    return


@app.cell
def _(beispiel):
    class _Student:
        def __init__(self, name, matrikelnummer):
            self.name = name
            self.matrikelnummer = matrikelnummer

        def beschreibung(self):
            return f"Student: {self.name}"

    class _Dozent:
        def __init__(self, name, fach):
            self.name = name
            self.fach = fach

        def beschreibung(self):
            return f"Dozent: {self.name} · {self.fach}"

    _personen = [_Student("Mara", 47), _Dozent("Sam", "Python")]
    beispiel(
        "Polymorphismus · gleicher Aufruf",
        "Beide Objekte verstehen `beschreibung()`. Der Aufruf bleibt gleich; das Ergebnis hängt vom konkreten Objekt ab.",
        'class Student:\n    def __init__(self, name, matrikelnummer):\n        self.name = name\n        self.matrikelnummer = matrikelnummer\n\n    def beschreibung(self):\n        return f"Student: {self.name}"\n\nclass Dozent:\n    def __init__(self, name, fach):\n        self.name = name\n        self.fach = fach\n\n    def beschreibung(self):\n        return f"Dozent: {self.name} · {self.fach}"',
        aufrufe=[
            ('personen = [\n    Student("Mara", 47),\n    Dozent("Sam", "Python"),\n]\nfor person in personen:\n    print(person.beschreibung())',),
            *[(f"# {person.beschreibung()}",) for person in _personen],
        ],
    )
    return


@app.cell
def _(beispiel):
    class Gast:
        def __init__(self, name):
            self.name = name

        def beschreibung(self):
            return f"Gast: {self.name}"

    def drucke_beschreibungen(objekte):
        return [objekt.beschreibung() for objekt in objekte]

    _ergebnis = drucke_beschreibungen([Gast("Noah")])
    beispiel(
        "Duck Typing · passendes Verhalten",
        "`Gast` muss nicht von `Student` erben. Es reicht, dass das Objekt die aufgerufene Methode `beschreibung()` anbietet.",
        'class Gast:\n    def __init__(self, name):\n        self.name = name\n\n    def beschreibung(self):\n        return f"Gast: {self.name}"\n\ndef drucke_beschreibungen(objekte):\n    return [objekt.beschreibung() for objekt in objekte]',
        aufrufe=[
            ('gast = Gast("Noah")',),
            ("drucke_beschreibungen([gast])", _ergebnis),
        ],
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Reisezeiten vergleichen", "jetzt"),
        mo.md("""
    `Fahrrad` und `Bus` erben von `Verkehrsmittel`. Ergänze jeweils `dauer(km)` in Minuten:

    - Fahrrad: 4 Minuten pro km
    - Bus: 5 Minuten Wartezeit plus 2 Minuten pro km

    `Fussweg` erbt nicht und hat trotzdem `dauer(km)`. Für 3 km: `[12, 11, 36]`

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 2“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung):
    class _Verkehrsmittel:
        def dauer(self, km):
            return None

    class _Fahrrad(_Verkehrsmittel):
        def dauer(self, km):
            return 4 * km

    class _Bus(_Verkehrsmittel):
        def dauer(self, km):
            return 5 + 2 * km

    class _Fussweg:
        def dauer(self, km):
            return 12 * km

    _wege = [_Fahrrad(), _Bus(), _Fussweg()]
    loesung(
        2,
        "Reisezeiten vergleichen",
        "Jede Klasse rechnet die Dauer auf ihre eigene Art. `reisezeiten` ruft bei jedem Objekt einfach `dauer(km)` auf. `Fussweg` passt, obwohl es nicht erbt.",
        'class Verkehrsmittel:\n    def dauer(self, km):\n        return None\n\nclass Fahrrad(Verkehrsmittel):\n    def dauer(self, km):\n        return 4 * km\n\nclass Bus(Verkehrsmittel):\n    def dauer(self, km):\n        return 5 + 2 * km\n\nclass Fussweg:\n    def dauer(self, km):\n        return 12 * km',
        aufrufe=[
            ("def reisezeiten(wege, km):\n    return [weg.dauer(km)\n            for weg in wege]\n",),
            ("wege = [Fahrrad(), Bus(),\n        Fussweg()]",),
            ("reisezeiten(wege, 3)", [weg.dauer(3) for weg in _wege]),
        ],
    )
    return


@app.cell
def _(beispiel):
    class _Dozent:
        def __init__(self, name):
            self.name = name

        def beschreibung(self):
            return f"Kursleitung: {self.name}"

    class _Kurs:
        def __init__(self, titel, dozent):
            self.titel = titel
            self.dozent = dozent

        def kursleitung(self):
            return self.dozent.beschreibung()

    _kurs = _Kurs("Python", _Dozent("Sam"))
    beispiel(
        "Komposition · ein Kurs hat eine Kursleitung",
        "`Kurs` speichert ein `Dozent`-Objekt. Die Methode `kursleitung` delegiert die Beschreibung an diese Komponente.",
        'class Dozent:\n    def __init__(self, name):\n        self.name = name\n\n    def beschreibung(self):\n        return f"Kursleitung: {self.name}"\n\nclass Kurs:\n    def __init__(self, titel, dozent):\n        self.titel = titel\n        self.dozent = dozent\n\n    def kursleitung(self):\n        return self.dozent.beschreibung()',
        aufrufe=[
            ('dozent = Dozent("Sam")',),
            ('kurs = Kurs("Python", dozent)',),
            ("kurs.kursleitung()", _kurs.kursleitung()),
        ],
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Vererbung oder Komposition?

    | Beziehung | Frage | Beispiel |
    | --- | --- | --- |
    | Vererbung | Ist ein …? | Student ist eine Person |
    | Komposition | Hat ein …? | Kurs hat eine Kursleitung |

    Vererbung teilt gemeinsames Verhalten. Komposition verbindet eigenständige Objekte und kann Aufgaben an sie weitergeben.
    """),
        mo.center(mo.image(
            src=mo.notebook_dir() / "public/KlassendiagrammVererbung.png",
            alt="UML-Klassendiagramm: Student und Dozent erben von Person und überschreiben beschreibung; ein Kurs hat einen Dozenten als Kursleitung",
            width=760,
        )),
        mo.md("*Links: Student und Dozent sind Personen und überschreiben `beschreibung()` (Vererbung). Rechts: Ein Kurs hat einen Dozenten als Kursleitung (Komposition).*"),
    ], gap=1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Module und Packages

    Ein **Modul** ist eine Python-Datei. Es kann Funktionen, Klassen und Werte enthalten.

    Ein **Package** fasst zusammengehörige Module in einem Verzeichnis zusammen. Eine Datei `__init__.py` macht die öffentliche Struktur sichtbar.
    """)
    return


@app.cell
def _(beispiel):
    import math

    beispiel(
        "Ein Standardbibliotheks-Modul importieren",
        "Mit `import math` wird die Funktion über ihren Modulnamen verwendet. Das macht ihre Herkunft sichtbar.",
        "import math\nmath.sqrt(81), math.pi",
        (math.sqrt(81), math.pi),
    )
    return


@app.cell
def _(beispiel):
    from math import sqrt as wurzel

    beispiel(
        "Gezielt importieren und umbenennen",
        "`from ... import ...` bindet ausgewählte Namen direkt ein. Ein Alias kann einen langen oder fremdsprachigen Namen ersetzen.",
        "from math import sqrt as wurzel\nwurzel(144)",
        wurzel(144),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Aufbau eines eigenen Packages

    ```text
    simple_math_package/
    ├── __init__.py
    └── math_operations/
        ├── __init__.py
        ├── math.py
        └── simple_operations.py
    ```

    `__init__.py` bündelt die Namen, die ein Package nach außen anbieten möchte. `from ... import *` vermeiden: Es verschleiert, woher Namen stammen.
    """)
    return


@app.cell
def _(beispiel):
    from simple_math_package import add, subtract

    beispiel(
        "Funktionen aus dem Kurs-Package",
        "Die Funktionen liegen in Modulen unter `simple_math_package` und werden über dessen öffentliche Schnittstelle importiert.",
        "from simple_math_package import add, subtract\nadd(2, 3), subtract(10, 4)",
        (add(2, 3), subtract(10, 4)),
    )
    return


@app.cell
def _(beispiel):
    from simple_math_package import Matrix

    links = Matrix([[1, 2], [3, 4]])
    rechts = Matrix([[2, 1], [0, 3]])
    beispiel(
        "Eine Klasse aus dem Package importieren",
        "Neben Funktionen kann ein Package auch Klassen bereitstellen. `Matrix` bündelt die Daten und die passenden Methoden zum Addieren und Subtrahieren.",
        "from simple_math_package import Matrix\n\nlinks = Matrix([[1, 2], [3, 4]])\nrechts = Matrix([[2, 1], [0, 3]])\nlinks.add(rechts).data",
        links.add(rechts).data,
    )
    return


@app.cell
def _(beispiel):
    from kursverwaltung import Kurs as _Kurs
    from kursverwaltung import Kursverwaltung as _Kursverwaltung
    from kursverwaltung import Student as _Student

    _kurs = _Kurs("Python für Einsteiger", max_teilnehmende=2)
    _mara = _Student("Mara", student_id=1)
    _timo = _Student("Timo", student_id=2)
    _verwaltung = _Kursverwaltung()
    _verwaltung.kurs_hinzufuegen(_kurs)
    _angemeldet = (
        _verwaltung.student_einschreiben(_mara, _kurs.titel),
        _verwaltung.student_einschreiben(_timo, _kurs.titel),
    )
    beispiel(
        "Ein Package zusammenspielen lassen",
        "Die Kursverwaltung verteilt Klassen auf Module. Hier werden Kurs und Student verbunden und beide Anmeldungen über die Verwaltung verarbeitet.",
        'from kursverwaltung import Kurs, Kursverwaltung, Student\n\nkurs = Kurs("Python für Einsteiger", max_teilnehmende=2)\nverwaltung = Kursverwaltung()\nverwaltung.kurs_hinzufuegen(kurs)\n\nmara = Student("Mara", student_id=1)\ntimo = Student("Timo", student_id=2)',
        aufrufe=[
            ("verwaltung.student_einschreiben(mara, kurs.titel)", _angemeldet[0]),
            ("verwaltung.student_einschreiben(timo, kurs.titel)", _angemeldet[1]),
            ("kurs.teilnehmende_namen()", _kurs.teilnehmende_namen()),
        ],
        untereinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Fehlermeldungen lesen

    Eine Fehlermeldung heißt in Python **Traceback**. Lies sie **von unten nach oben**:

    ```text
    Traceback (most recent call last):
      File "kursprogramm.py", line 9, in <module>
        konto.einzahlen(50)
    TypeError: Konto.einzahlen() takes 1 positional argument but 2 were given
    ```

    1. **Letzte Zeile:** Fehlerart und Nachricht, hier `TypeError`.
    2. **Darüber:** die Zeile, in der der Fehler auftrat.
    3. **Weiter oben:** von wo diese Stelle aufgerufen wurde.

    In marimo steht die Meldung rot unter der Zelle. Bei mehreren roten Zellen mit der **ersten** beginnen.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Typische Fehlerarten bei Klassen und Modulen

    | Fehlerart | Bedeutung | Häufige Ursache |
    | --- | --- | --- |
    | `NameError` | Name ist unbekannt | Tippfehler, Zelle noch nicht ausgeführt |
    | `AttributeError` | Objekt hat dieses Attribut nicht | Tippfehler, `self.` vergessen |
    | `TypeError` | Aufruf passt nicht zur Funktion | `self` in der Methode vergessen, Argument fehlt |
    | `ModuleNotFoundError` | Modul nicht gefunden | Tippfehler, falscher Ordner |
    | `ImportError` | Name fehlt im Modul | Name nicht in `__init__.py` angeboten |

    Die Nachricht nennt oft schon den Namen, der nicht passt. Manchmal macht Python einen Vorschlag: `Did you mean …?`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    import traceback as _traceback

    def fehlerbeispiel(titel, erklaerung, code):
        """Führt fehlerhaften Beispielcode aus und zeigt die letzte Zeile der Fehlermeldung."""
        try:
            exec(code, {})
            meldung = "Kein Fehler"
        except Exception as _fehler:  # noqa: BLE001
            meldung = _traceback.format_exception_only(_fehler)[-1].strip()
        return mo.md(
            f"## {titel}\n\n"
            f"{erklaerung}\n\n"
            f"**Python-Code**\n\n"
            f"```python\n{code}\n```\n\n"
            f"**Fehlermeldung**\n\n"
            f"```text\n{meldung}\n```"
        )

    return (fehlerbeispiel,)


@app.cell(hide_code=True)
def _(fehlerbeispiel):
    fehlerbeispiel(
        "AttributeError · Tippfehler im Attribut",
        "Das Objekt hat kein Attribut `tittel`. Python schlägt den ähnlichen Namen `titel` vor.",
        'class Kurs:\n    def __init__(self, titel):\n        self.titel = titel\n\nkurs = Kurs("Python")\nkurs.tittel',
    )
    return


@app.cell(hide_code=True)
def _(fehlerbeispiel):
    fehlerbeispiel(
        "TypeError · self vergessen",
        "Beim Aufruf `kurs.beschreibung()` übergibt Python das Objekt automatisch als erstes Argument. Ohne `self` in der Definition passt die Anzahl nicht.",
        'class Kurs:\n    def beschreibung():\n        return "Python-Kurs"\n\nkurs = Kurs()\nkurs.beschreibung()',
    )
    return


@app.cell(hide_code=True)
def _(fehlerbeispiel):
    fehlerbeispiel(
        "ModuleNotFoundError · Modul nicht gefunden",
        "Python sucht ein Modul mit genau diesem Namen. Prüfe die Schreibweise und ob das Notebook im Ordner `kurstag_04` gestartet wurde.",
        "import kursverwaltng",
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Fehler finden", "jetzt"),
        mo.md("""
    Die Klasse `Konto` enthält **zwei Fehler**. Die Zelle im Arbeitsheft ist deshalb zuerst rot.

    - Lies die letzte Zeile der Meldung: Welche Fehlerart ist es, welcher Name wird genannt?
    - Behebe den Fehler, führe die Zelle erneut aus und lies die nächste Meldung.
    - Am Ende soll `konto_antwort` den Wert `('Mara', 50)` haben.

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 3“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung):
    class _Konto:
        def __init__(self, inhaber, stand=0):
            self.inhaber = inhaber
            self.stand = stand

        def einzahlen(self, betrag):
            self.stand = self.stand + betrag
            return self.stand

    _konto = _Konto("Mara")
    _konto.einzahlen(50)
    loesung(
        3,
        "Fehler finden",
        "Erst meldet Python `TypeError: Konto.einzahlen() takes 1 positional argument but 2 were given`: In der Methode fehlt `self`. Danach meldet es `AttributeError: 'Konto' object has no attribute 'kontostand'`: Das Attribut heißt `stand`.",
        'class Konto:\n    def __init__(self, inhaber, stand=0):\n        self.inhaber = inhaber\n        self.stand = stand\n\n    def einzahlen(self, betrag):\n        self.stand = self.stand + betrag\n        return self.stand\n\nkonto = Konto("Mara")\nkonto.einzahlen(50)\nkonto_antwort = (konto.inhaber, konto.stand)',
        (_konto.inhaber, _konto.stand),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehmen wir mit

    - Klassen verbinden benannte Daten mit Verhalten.
    - Methoden können den Zustand eines Objekts verändern.
    - Vererbung beschreibt „ist ein“, Komposition beschreibt „hat ein“.
    - Module und Packages halten zusammengehörigen Code in übersichtlichen Dateien.
    - Fehlermeldungen von unten lesen: Fehlerart, Nachricht, dann die genannte Zeile.

    **Rückblick:** Welche Struktur hilft dir, den nächsten Python-Code verständlicher zu machen?
    """)
    return


if __name__ == "__main__":
    app.run()
