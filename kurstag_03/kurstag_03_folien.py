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
    layout_file="layouts/kurstag_03_folien.slides.json",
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
        <h1 class="vhs-kursstart-title">Kurstag 3<span>Funktionen</span></h1>
        <p class="vhs-kursstart-summary">Programme mit Funktionen wiederverwendbar machen und Funktionen auf ganze Listen anwenden.</p>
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

    Funktionen, Parameter, Standardwerte und Rückgabewerte, danach `lambda`, `map` und `filter`.

    Innere Funktionen und `reduce` sind Zusatzstoff.

    **Nächstes Mal in Kurstag 4:** Klassen, Vererbung, Module und Packages.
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

    Im Terminal im Ordner `kurstag_03`:

    ```sh
    uv run kurstag_03_folien.py
    ```

    Für Live-Coding und die Folienansicht:

    ```sh
    uvx  marimo edit kurstag_03_folien.py
    ```

    Mit den Pfeiltasten blättern. **C** öffnet den Code der aktuellen Zelle; **Shift+Enter** führt sie aus.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Funktionen

    Eine Funktion bündelt eine Aufgabe unter einem Namen. Sie kann Eingaben annehmen und ein Ergebnis zurückgeben.

    /// note | Grundform
    ```python
    def funktionsname(parameter):
        anweisungen
        return ergebnis
    ```

    **Definieren** legt die Funktion an. **Aufrufen** führt ihren eingerückten Block aus.
    ///
    """)
    return


@app.cell
def _(beispiel):
    def _begruesse(name):
        return f"Hallo, {name}!"

    beispiel(
        "Eine Funktion aufrufen",
        "Der Parameter `name` erhält beim Aufruf den übergebenen Wert.",
        'def begruesse(name):\n    return f"Hallo, {name}!"',
        aufrufe=[
            ('begruesse("Mara")', _begruesse("Mara")),
            ('begruesse("Timo")', _begruesse("Timo")),
        ],
        untereinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Parameter und Argumente

    **Parameter** stehen in der Funktionsdefinition. **Argumente** sind die konkreten Werte beim Aufruf.

    ```python
    def voller_name(vorname, nachname):  # vorname und nachname sind Parameter
        return f"{vorname} {nachname}"

    voller_name("Ada", "Lovelace")  # Ergebnis: "Ada Lovelace"
    ```
    """)
    return


@app.cell(hide_code=True)
def _(beispiel):
    def _voller_name(vorname, nachname):
        return f"{vorname} {nachname}"

    beispiel(
        "Mehrere Parameter",
        "Positionsargumente werden von links nach rechts zugeordnet: Vorname, dann Nachname. Vertauschen ändert die Bedeutung.",
        'def voller_name(vorname, nachname):\n    return f"{vorname} {nachname}"\n\nvoller_name("Ada", "Lovelace")\nvoller_name("Lovelace", "Ada")',
        f'"{_voller_name("Ada", "Lovelace")}" · vertauscht: "{_voller_name("Lovelace", "Ada")}"',
    )
    return


@app.cell
def _(beispiel):
    def _beschreibe_kurs(titel, plaetze):
        return f"{titel}: {plaetze} Plätze"

    beispiel(
        "Keyword-Argumente",
        "Die Parameternamen machen die Zuordnung sichtbar. Deshalb dürfen Keyword-Argumente in anderer Reihenfolge stehen.",
        'def beschreibe_kurs(titel, plaetze):\n    return f"{titel}: {plaetze} Plätze"\n\nbeschreibe_kurs("Python", 12)\nbeschreibe_kurs(plaetze=12, titel="Python")',
        (_beschreibe_kurs("Python", 12), _beschreibe_kurs(plaetze=12, titel="Python")),
    )
    return


@app.cell
def _(beispiel):
    def _begruesse(name, text="Guten Tag"):
        return f"{text}, {name}!"

    beispiel(
        "Standardwerte",
        "Ein Standardwert wird verwendet, wenn beim Aufruf kein anderes Argument angegeben ist.",
        'def begruesse(name, text="Guten Tag"):\n    return f"{text}, {name}!"\n\n(begruesse("Mara"), begruesse("Mara", text="Hallo"))',
        (_begruesse("Mara"), _begruesse("Mara", text="Hallo")),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## `return` gibt ein Ergebnis zurück

    Eine Funktion kann einen berechneten Wert an die aufrufende Stelle zurückgeben. Ohne `return` ist der Rückgabewert `None`.

    `print(...)` zeigt Text an. `return` macht einen Wert für weitere Berechnungen verfügbar.
    """)
    return


@app.cell
def _(beispiel):
    def preis_mit_rabatt(preis, rabatt):
        return preis * (1 - rabatt)

    grundpreis = 50
    endpreis = preis_mit_rabatt(grundpreis, 0.1)
    beispiel(
        "Mit dem Rückgabewert weiterrechnen",
        "Die Funktion liefert den Preis zurück. Der Aufrufer speichert und verwendet ihn weiter.",
        "def preis_mit_rabatt(preis, rabatt):\n    return preis * (1 - rabatt)\n\nendpreis = preis_mit_rabatt(50, 0.1)",
        endpreis,
    )
    return


@app.cell
def _(beispiel):
    def min_max(werte):
        return min(werte), max(werte)

    beispiel(
        "Mehrere Werte zurückgeben",
        "Mehrere Rückgabewerte werden zu einem Tupel zusammengefasst und können beim Aufruf entpackt werden.",
        "def min_max(werte):\n    return min(werte), max(werte)\n\nkleinster, groesster = min_max([7, 2, 9, 4])\nkleinster, groesster",
        min_max([7, 2, 9, 4]),
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Eintritt berechnen", "jetzt"),
        mo.md("""
    Ein Museum: Erwachsene zahlen 8 €, Kinder 5 €.

    Schreibe `eintrittspreis(erwachsene, kinder=0)`.

    - `eintrittspreis(2)` ergibt `16`
    - `eintrittspreis(2, kinder=3)` ergibt `31`

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 1“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung):
    def _eintrittspreis(erwachsene, kinder=0):
        return erwachsene * 8 + kinder * 5

    loesung(
        1,
        "Eintritt berechnen",
        "Jede Gruppe wird mit ihrem Preis multipliziert. Ohne Angabe gilt `kinder=0`, dann zählen nur die Erwachsenen.",
        "def eintrittspreis(erwachsene, kinder=0):\n    return erwachsene * 8 + kinder * 5\n\n(eintrittspreis(2), eintrittspreis(2, kinder=3))",
        (_eintrittspreis(2), _eintrittspreis(2, kinder=3)),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Lokale Variablen

    Namen, die in einer Funktion entstehen, sind dort lokal. So bleiben die Schritte einer Funktion von anderen Programmteilen getrennt.

    Verwende sprechende Namen und gib Ergebnisse mit `return` ausdrücklich zurück.
    """)
    return


@app.cell
def _(beispiel):
    def mittelwert(werte):
        anzahl = len(werte)
        summe = sum(werte)
        return summe / anzahl

    beispiel(
        "Eine Funktion in Schritte gliedern",
        "Die lokalen Namen `anzahl` und `summe` helfen, den Rechenweg zu lesen.",
        "def mittelwert(werte):\n    anzahl = len(werte)\n    summe = sum(werte)\n    return summe / anzahl\n\nmittelwert([2, 4, 6])",
        mittelwert([2, 4, 6]),
    )
    return


@app.cell
def _(beispiel):
    def mittelwert_mit_hilfsfunktion(werte):
        def total(zahlen):
            return sum(zahlen)

        return total(werte) / len(werte)

    beispiel(
        "Innere Funktionen · Zusatzteil",
        "Eine innere Funktion ist nur innerhalb der äußeren Funktion verfügbar. Sie passt für einen Hilfsschritt, der dort gebraucht wird.",
        "def mittelwert(werte):\n    def total(zahlen):\n        return sum(zahlen)\n    return total(werte) / len(werte)\n\nmittelwert([2, 4, 6])",
        mittelwert_mit_hilfsfunktion([2, 4, 6]),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Funktionen als Argumente

    In Python sind Funktionen Werte. Eine Funktion kann eine andere Funktion als Argument erhalten.

    Das ist nützlich, wenn dieselbe Ablauflogik mit unterschiedlichen Aktionen arbeiten soll.
    """)
    return


@app.cell
def _(beispiel):
    def transformiere(texte, funktion):
        return [funktion(text) for text in texte]

    beispiel(
        "Verhalten übergeben",
        "Die Funktion `transformiere` bestimmt nicht selbst, wie ein Text verändert wird. Diese Aufgabe übernimmt das Argument `funktion`.",
        'def transformiere(texte, funktion):\n    return [funktion(text) for text in texte]\n\ntransformiere(["anna", "ben"], str.title)',
        transformiere(["anna", "ben"], str.title),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Lambda-Funktionen

    `lambda` erzeugt eine kurze Funktion aus einem einzelnen Ausdruck.

    ```python
    lambda parameter: ausdruck
    ```

    Lambda eignet sich vor allem dort, wo eine kurze Funktion direkt gebraucht wird. Für mehrere Schritte ist `def` lesbarer.
    """)
    return


@app.cell
def _(beispiel):
    quadriere = lambda zahl: zahl**2
    beispiel(
        "Eine kurze Funktion",
        "Die Lambda-Funktion nimmt `zahl` entgegen und gibt den Wert des Ausdrucks `zahl**2` zurück.",
        "quadriere = lambda zahl: zahl**2\nquadriere(5)",
        quadriere(5),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## `map` · jedes Element umwandeln

    `map(funktion, folge)` wendet eine Funktion auf jedes Element an. Das Ergebnis ist ein Iterator; `list(...)` macht die Werte sichtbar.

    Für eine reine Umwandlung ist eine Listen-Abstraktion oft genauso klar oder klarer.
    """)
    return


@app.cell
def _(beispiel):
    laengen = list(map(lambda wort: len(wort), ["Code", "Daten", "KI"]))
    beispiel(
        "Lambda direkt verwenden",
        "Die Lambda-Funktion braucht keinen eigenen Namen. `map` wendet sie auf jedes Wort an.",
        'list(map(lambda wort: len(wort), ["Code", "Daten", "KI"]))',
        laengen,
    )
    return


@app.cell
def _(beispiel):
    _namen = ["anna", "ben", "carla"]
    _gross = list(map(str.title, _namen))
    beispiel(
        "Namen vereinheitlichen",
        "`str.title` ist die Funktion, die `map` auf jeden Namen anwendet.",
        "namen = ['anna', 'ben', 'carla']\nlist(map(str.title, namen))",
        _gross,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## `filter` · passende Elemente auswählen

    `filter(funktion, folge)` behält die Elemente, für die die Funktion `True` liefert.

    Die Prüf-Funktion heißt **Prädikat**. Sie sollte eine klare Wahr/Falsch-Frage beantworten.
    """)
    return


@app.cell
def _(beispiel):
    _punkte = [12, 5, 18, 9, 20]
    _bestanden = list(filter(lambda punkt: punkt >= 10, _punkte))
    beispiel(
        "Punkte filtern",
        "Das Prädikat prüft, ob ein Punktestand mindestens 10 beträgt.",
        "punkte = [12, 5, 18, 9, 20]\nlist(filter(lambda punkt: punkt >= 10, punkte))",
        _bestanden,
    )
    return


@app.cell
def _(beispiel):
    namen_mit_a = list(
        map(
            str.title,
            filter(lambda name: "a" in name, ["frank", "egon", "karl"]),
        )
    )
    beispiel(
        "Filtern und umwandeln",
        "Zuerst wählt `filter` Namen mit `a` aus. Danach schreibt `map` sie einheitlich.",
        'namen = ["frank", "egon", "karl"]\nlist(map(str.title, filter(lambda name: "a" in name, namen)))',
        namen_mit_a,
    )
    return


@app.cell
def _(beispiel):
    _punkte = [12, 5, 18, 9, 20]
    _bestanden = [punkt for punkt in _punkte if punkt >= 10]
    beispiel(
        "Dieselbe Auswahl als Listen-Abstraktion",
        "Eine Listen-Abstraktion drückt Umwandeln und Filtern kompakt aus. Wähle die Form, die für die Aufgabe am besten lesbar ist.",
        "punkte = [12, 5, 18, 9, 20]\n[punkt for punkt in punkte if punkt >= 10]",
        _bestanden,
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Warme Tage umrechnen", "jetzt"),
        mo.md("""
    Temperaturen einer Woche in °C: `[18, 25, 12, 30, 20]`

    - mit `filter` die Tage ab 20 °C auswählen: `[25, 30, 20]`
    - mit `map` in Fahrenheit umrechnen (`c * 9 / 5 + 32`): `[77.0, 86.0, 68.0]`

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 2“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(loesung):
    _temperaturen = [18, 25, 12, 30, 20]
    _warm = list(filter(lambda c: c >= 20, _temperaturen))
    _fahrenheit = list(map(lambda c: c * 9 / 5 + 32, _warm))
    loesung(
        2,
        "Warme Tage umrechnen",
        "`filter` behält die Tage, für die das Prädikat `True` liefert. `map` wendet die Umrechnung auf jeden übrig gebliebenen Wert an.",
        "temperaturen = [18, 25, 12, 30, 20]\nwarm = list(filter(lambda c: c >= 20, temperaturen))\nfahrenheit = list(map(lambda c: c * 9 / 5 + 32, warm))",
        aufrufe=[("warm", _warm), ("fahrenheit", _fahrenheit)],
        untereinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## `reduce` · viele Werte zu einem verbinden

    `functools.reduce` führt eine Funktion wiederholt auf zwei Werte an. Ein **Startwert** legt das erste Zwischenergebnis fest.

    Für Summe und Produkt sind `sum` und `math.prod` meist einfacher. `reduce` ist sinnvoll, wenn genau dieses schrittweise Zusammenführen gebraucht wird.
    """)
    return


@app.cell
def _(beispiel):
    from functools import reduce as _reduce_produkt

    _produkt = _reduce_produkt(lambda bisher, zahl: bisher * zahl, [2, 3, 4], 1
                              )
    beispiel(
        "Werte schrittweise zusammenführen",
        "`bisher` startet bei 1. In jedem Schritt wird mit der nächsten Zahl multipliziert.",
        "from functools import reduce\nreduce(lambda bisher, zahl: bisher * zahl, [2, 3, 4], 1)",
        _produkt,
    )
    return


@app.cell
def _(beispiel):
    from functools import reduce as _reduce_fakultaet

    _fakultaet = _reduce_fakultaet(lambda bisher, zahl: bisher * zahl, range(1, 6), 1)
    beispiel(
        "Fakultät mit `reduce` · Zusatzbeispiel",
        "Der Startwert 1 ist wichtig: Er ist das neutrale Element der Multiplikation und funktioniert auch bei einer leeren Folge.",
        "from functools import reduce\nreduce(lambda bisher, zahl: bisher * zahl, range(1, 6), 1)",
        _fakultaet,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehmen wir mit

    - Funktionen geben wiederverwendbaren Aufgaben einen Namen.
    - `return` übergibt Werte an den aufrufenden Code, Standardwerte machen Parameter optional.
    - `map`, `filter` und `reduce` wenden Funktionen auf Folgen an.

    **Rückblick:** Wo hätte dir eine eigene Funktion in Kurstag 2 schon geholfen?
    """)
    return


if __name__ == "__main__":
    app.run()
