# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo",
#     "matplotlib==3.10.8",
#     "numpy==2.4.2",
#     "pillow==12.0.0",
#     "scikit-learn==1.8.0",
#     "scipy>=1.17.1",
# ]
# ///

# Zellenausdrücke und Rückgaben gehören zum marimo-Notebook-Format.
# ruff: noqa: B018, PLR1711, UP003

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    width="medium",
    layout_file="layouts/kurstag_08_folien.slides.json",
    css_file="layouts/folien.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    import pprint as _pprint
    import io

    import matplotlib.pyplot as plt
    import numpy as np
    from PIL import Image, ImageOps
    from sklearn.datasets import load_digits, load_iris
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler

    def _ausgabe(ergebnis):
        """Tabellen als HTML, Diagramme unverändert, alles andere als Text anzeigen."""
        if isinstance(ergebnis, (str, np.ndarray)):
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
    return (
        ConfusionMatrixDisplay,
        Image,
        ImageOps,
        LogisticRegression,
        Pipeline,
        StandardScaler,
        accuracy_score,
        beispiel,
        io,
        load_digits,
        load_iris,
        loesung,
        np,
        plt,
        train_test_split,
        uebung_kopf,
    )


@app.cell(hide_code=True)
def _(mo):
    from base64 import b64encode as _b64encode

    _logo_data = _b64encode((mo.notebook_dir() / "public/vhs-dresden-logo.png").read_bytes()).decode("ascii")
    _cover_html = """
    <style>
      .vhs-kursstart { box-sizing: border-box; min-height: 440px; padding: 2.2rem 2.5rem; overflow: hidden; position: relative; border: 1px solid #d7e3ef; border-left: 10px solid #082f5b; border-radius: 24px; background: radial-gradient(circle at 92% 8%, rgba(255,184,40,.22) 0 15%, transparent 15.5%), linear-gradient(125deg,#fbfdff 0%,#f0f5fb 58%,#e4eef7 100%); color: #102f51; font-family: system-ui,sans-serif; }
      .vhs-copy { position: relative; z-index: 1; max-width: calc(100% - 270px); }
      .vhs-logo { display: inline-block; margin-bottom: 1.4rem; padding: .5rem .8rem; border-radius: 12px; background: #fff; box-shadow: 0 6px 20px rgba(7,40,74,.08); }
      .vhs-logo img { display: block; width: min(290px,62vw); height: auto; }
      .vhs-series { margin: 0 0 .4rem; color: #147e9e; font-size: .86rem; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; }
      .vhs-title { margin: 0; color: #082f5b; font-size: clamp(2.1rem,4.3vw,3.6rem); font-weight: 800; line-height: 1.05; }
      .vhs-title span { display: block; margin-top: .25rem; color: #17668e; font-size: .68em; }
      .vhs-summary { max-width: 39rem; margin: 1rem 0 1.25rem; color: #38526d; font-size: 1.08rem; line-height: 1.5; }
      .vhs-motto { display: inline-block; padding: .55rem .85rem; border: 1px solid #cfdeeb; border-radius: 999px; background: rgba(255,255,255,.78); color: #173a5d; font-size: .9rem; font-weight: 650; }
      .vhs-motto b { padding: 0 .35rem; color: #ed6a32; }
      .vhs-art { position: absolute; top: 50%; right: 4%; transform: translateY(-50%); display: grid; place-items: center; width: 220px; height: 220px; border: 1px solid rgba(8,47,91,.12); border-radius: 50%; background: rgba(255,255,255,.48); box-shadow: inset 0 0 0 15px rgba(255,255,255,.28); }
      .vhs-core { display: grid; place-items: center; width: 134px; height: 134px; border-radius: 50%; background: #082f5b; box-shadow: 0 16px 30px rgba(8,47,91,.2); color: white; font-size: 3rem; font-weight: 850; letter-spacing: -.08em; }
      .vhs-dot { position: absolute; display: block; width: 34px; height: 34px; border-radius: 50%; box-shadow: 0 4px 14px rgba(8,47,91,.12); }
      .vhs-dot.one { top: 10px; left: 91px; width: 29px; height: 29px; background: #f6b627; }
      .vhs-dot.two { top: 72px; right: 5px; background: #e84b3c; }
      .vhs-dot.three { right: 31px; bottom: 17px; width: 27px; height: 27px; background: #39a5d6; }
      .vhs-dot.four { bottom: 31px; left: 12px; width: 39px; height: 39px; background: #ef6d32; }
      .vhs-dot.five { top: 50px; left: 20px; width: 22px; height: 22px; background: #318fc0; }
      @media (max-width:680px) { .vhs-kursstart { min-height:390px; padding:1.5rem; } .vhs-copy { max-width:none; } .vhs-art { display:none; } }
    </style>
    <section class="vhs-kursstart">
      <div class="vhs-copy">
        <div class="vhs-logo"><img src="data:image/png;base64,__VHS_LOGO__" alt="Volkshochschule Dresden e.V."></div>
        <p class="vhs-series">Python für Daten und KI</p>
        <h1 class="vhs-title">Kurstag 8<span>Maschinelles Lernen</span></h1>
        <p class="vhs-summary">Wie ein Modell aus Beispielen lernt und Ziffern auf Bildern erkennt.</p>
        <div class="vhs-motto">Daten <b>·</b> Modell <b>·</b> Vorhersage</div>
      </div>
      <div class="vhs-art" aria-hidden="true"><div class="vhs-core">ML</div><i class="vhs-dot one"></i><i class="vhs-dot two"></i><i class="vhs-dot three"></i><i class="vhs-dot four"></i><i class="vhs-dot five"></i></div>
    </section>
    """
    mo.Html(_cover_html.replace("__VHS_LOGO__", _logo_data))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Unser Weg heute

    Ein Modell lernt aus Bildern, handgeschriebene Ziffern zu erkennen. Wir bereiten Daten vor, trainieren, sagen vorher und prüfen das Ergebnis.

    **Leitfrage:** Woher wissen wir, ob ein Modell wirklich etwas gelernt hat?

    **Zum Schluss:** Wir testen das Modell mit einer selbst geschriebenen Ziffer.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Gemeinsam am Rechner

    - Zu zweit: Eine Person tippt, die andere erklärt und prüft.
    - Nach jeder Übung die Rollen wechseln.
    - Erst überlegen, was das Modell vorhersagen müsste, dann ausführen und vergleichen.
    - Bei einem Fehler die erste rote Zelle lesen und dort beginnen.

    **Schon Erfahrung?** Bearbeite den Zusatzteil im Arbeitsheft.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das Notebook öffnen

    Im Terminal im Ordner `kurstag_08`:

    ```sh
    uvx marimo run --sandbox kurstag_08_folien.py
    ```

    Für Live-Coding und die Folienansicht:

    ```sh
    uvx marimo edit --sandbox kurstag_08_folien.py
    ```

    `--sandbox` installiert Scikit-Learn automatisch mit. Die Daten sind schon enthalten. Mit den Pfeiltasten blättern. **C** öffnet den Code der aktuellen Zelle; **Shift+Enter** führt sie aus.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Kurz zurück zu Kurstag 5 bis 7

    - Eine Tabelle hat **Zeilen** und **Spalten**.
    - Im Streudiagramm haben wir geschaut, ob zwei Spalten zusammenhängen.

    Heute sucht ein Modell solche Zusammenhänge selbst, und zwar in vielen Spalten gleichzeitig. Dafür gibt es eigene Wörter:

    | In der Tabelle | Beim maschinellen Lernen |
    | --- | --- |
    | Zeile | Beispiel |
    | Spalte | Merkmal |
    | gesuchte Spalte | Ziel oder Label |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Regeln oder Beispiele

    **Bisher:** Wir schreiben die Regeln selbst, zum Beispiel `if umsatz > 500`. Das klappt, wenn sich die Regel klar beschreiben lässt.

    **Heute:** Jeder Mensch schreibt eine 4 ein wenig anders. Alle Formen als Regel aufzuschreiben ist kaum möglich. Stattdessen zeigen wir dem Modell viele Bilder zusammen mit der richtigen Antwort.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Überwachtes Lernen

    Beim überwachten Lernen kennen wir zu jedem Trainingsbeispiel die richtige Antwort.

    - **`X`** enthält die Merkmale: eine Zeile je Beispiel, eine Spalte je Merkmal.
    - **`y`** enthält die richtigen Antworten, die Labels.
    - Das **Modell** lernt, von `X` auf `y` zu schließen.

    Die Namen `X` und `y` sind in Scikit-Learn üblich. Das große `X` erinnert an eine ganze Tabelle, das kleine `y` an eine einzelne Spalte.
    """)
    return


@app.cell
def _(beispiel, load_digits):
    digits = load_digits()
    X = digits.data
    y = digits.target
    beispiel(
        "Handgeschriebene Ziffern laden",
        "Scikit-Learn bringt kleine Bilder handgeschriebener Ziffern mit. `shape` zeigt: 1797 Beispiele mit je 64 Merkmalen.",
        'from sklearn.datasets import load_digits\n\ndigits = load_digits()\nX = digits.data\ny = digits.target\nX.shape',
        X.shape,
    )
    return X, digits, y


@app.cell
def _(beispiel, digits, plt, y):
    _fig, _achsen = plt.subplots(2, 5, figsize=(6, 3))
    for _ax, _bild, _label in zip(_achsen.flat, digits.images, y):
        _ax.imshow(_bild, cmap="gray_r")
        _ax.set_title(f"Label {_label}")
        _ax.axis("off")
    beispiel(
        "Bilder und richtige Antworten",
        "`zip` nimmt je eine Zeichenfläche, ein Bild und ein Label. `imshow` zeichnet Zahlen als Bild.",
        'import matplotlib.pyplot as plt\n\nfig, achsen = plt.subplots(2, 5, figsize=(6, 3))\nfor ax, bild, label in zip(achsen.flat, digits.images, y):\n    ax.imshow(bild, cmap="gray_r")\n    ax.set_title(f"Label {label}")\n    ax.axis("off")\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Pixel werden zu Merkmalen

    Ein Bild besteht aus 8 × 8 Pixeln. Jeder Pixel ist eine Zahl von 0 (weiß) bis 16 (schwarz).

    ```text
    Bild mit 8 × 8 Pixeln  →  Zeile mit 64 Zahlen  →  Label 0 bis 9
    ```

    In `digits.images` liegen die Bilder als Quadrat, in `digits.data` dieselben Zahlen als lange Zeile. Das Modell bekommt die Zeile.
    """)
    return


@app.cell
def _(beispiel, digits):
    _bild = digits.images[0]
    beispiel(
        "Ein Bild als Zahlen",
        "Kneif die Augen zusammen: Die großen Zahlen bilden eine 0. `astype(int)` lässt die Nachkommastellen weg.",
        'bild = digits.images[0]\nbild.astype(int)',
        _bild.astype(int),
        nebeneinander=True,
    )
    return


@app.cell
def _(X, beispiel):
    beispiel(
        "Dasselbe Bild als Zeile",
        "Alle acht Bildzeilen hängen hintereinander. Diese 64 Zahlen sind die Merkmale des ersten Beispiels.",
        'X[0].astype(int)',
        X[0].astype(int),
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Schwertlilien kennenlernen", "jetzt"),
        mo.md("""
    Neue Daten: 150 Schwertlilien (englisch *iris*) aus drei Arten. Gemessen wurden Länge und Breite der Kelch- und Blütenblätter in cm. `blumen = load_iris()` ist genauso aufgebaut wie `digits`.

    - `merkmale`: die gemessenen Werte
    - `arten`: die richtigen Arten als Zahlen 0, 1 und 2
    - `groesse`: Anzahl der Blumen und der Merkmale. Erwartet: `(150, 4)`

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 1“ bearbeiten, ca. 5 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(load_iris, loesung):
    blumen = load_iris()
    merkmale = blumen.data
    arten = blumen.target
    groesse = merkmale.shape
    loesung(
        1,
        "Schwertlilien kennenlernen",
        "150 Blumen mit je vier Merkmalen. Die Arten heißen setosa (0), versicolor (1) und virginica (2).",
        'from sklearn.datasets import load_iris\n\nblumen = load_iris()\nmerkmale = blumen.data\narten = blumen.target\ngroesse = merkmale.shape\ngroesse',
        groesse,
        nebeneinander=True,
    )
    return arten, blumen, groesse, merkmale


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Trainingsdaten und Testdaten

    Wer nur Aufgaben prüft, die vorher geübt wurden, erfährt nicht, ob etwas verstanden wurde. Deshalb legen wir einen Teil der Beispiele zurück.

    - **Trainingsdaten:** Daraus lernt das Modell.
    - **Testdaten:** Damit prüfen wir es. Beim Training sieht es sie nicht.

    Drei Angaben für `train_test_split`:

    - `test_size=0.2` legt 20 % zurück.
    - `stratify=y` verteilt alle Labels gleichmäßig auf beide Teile.
    - `random_state=42` sorgt dafür, dass alle dieselbe Aufteilung bekommen.
    """)
    return


@app.cell
def _(X, beispiel, train_test_split, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    beispiel(
        "Die Ziffern aufteilen",
        "`train_test_split` mischt die Beispiele und gibt vier Teile zurück.",
        'from sklearn.model_selection import train_test_split\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, stratify=y, random_state=42\n)\n{"Training": len(X_train), "Test": len(X_test)}',
        {"Training": len(X_train), "Test": len(X_test)},
    )
    return X_test, X_train, y_test, y_train


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Blumen zurücklegen", "jetzt"),
        mo.md("""
    Die Merkmale heißen ab jetzt `X_blumen`, die Arten `y_blumen`.

    - `aufteilung`: das Ergebnis von `train_test_split` mit 20 % Testdaten
    - Alle drei Arten sollen gleichmäßig verteilt sein. Verwende `random_state=42`.
    - Erwartet: 120 Blumen zum Trainieren, 30 zum Testen

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 2“ bearbeiten, ca. 5 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(blumen, loesung, train_test_split):
    X_blumen, y_blumen = blumen.data, blumen.target
    aufteilung = train_test_split(
        X_blumen, y_blumen, test_size=0.2, stratify=y_blumen, random_state=42
    )
    loesung(
        2,
        "Blumen zurücklegen",
        "Die Reihenfolge ist immer gleich: Merkmale zum Trainieren, Merkmale zum Testen, Arten zum Trainieren, Arten zum Testen.",
        'X_blumen, y_blumen = blumen.data, blumen.target\naufteilung = train_test_split(\n    X_blumen, y_blumen, test_size=0.2, stratify=y_blumen, random_state=42\n)\n[len(teil) for teil in aufteilung]',
        [len(teil) for teil in aufteilung],
    )
    return X_blumen, aufteilung, y_blumen


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Lernen und vorhersagen

    Fast alle Modelle in Scikit-Learn funktionieren gleich:

    - `modell.fit(X_train, y_train)` lernt aus den Trainingsbeispielen.
    - `modell.predict(X_test)` sagt Labels für neue Beispiele voraus.
    - `modell.score(X_test, y_test)` liefert den Anteil der richtigen Vorhersagen.

    `fit` bekommt Merkmale **und** Antworten, `predict` nur die Merkmale.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Zwei Schritte in einer Pipeline

    Eine Pipeline führt mehrere Schritte nacheinander aus:

    1. **`StandardScaler`** bringt alle Merkmale auf einen vergleichbaren Maßstab.
    2. **`LogisticRegression`** ordnet jedem Beispiel eine Klasse zu, hier eine Ziffer. Trotz des Namens sagt sie Klassen voraus, keine Messwerte.

    Mit `fit` lernt die Pipeline beide Schritte **nur aus den Trainingsdaten**. Bei `predict` wendet sie dieselbe Skalierung an.
    """)
    return


@app.cell
def _(
    LogisticRegression,
    Pipeline,
    StandardScaler,
    X_test,
    X_train,
    beispiel,
    y_train,
):
    modell = Pipeline([
        ("skalierung", StandardScaler()),
        ("klassifikation", LogisticRegression(max_iter=2000)),
    ])
    modell.fit(X_train, y_train)
    beispiel(
        "Das Modell bauen und trainieren",
        "`fit` lernt aus 1437 Bildern. Danach sagt das Modell die ersten fünf Testbilder vorher.",
        'from sklearn.linear_model import LogisticRegression\nfrom sklearn.pipeline import Pipeline\nfrom sklearn.preprocessing import StandardScaler\n\nmodell = Pipeline([\n    ("skalierung", StandardScaler()),\n    ("klassifikation", LogisticRegression(max_iter=2000)),\n])\nmodell.fit(X_train, y_train)\nmodell.predict(X_test[:5])',
        modell.predict(X_test[:5]),
        nebeneinander=True,
    )
    return (modell,)


@app.cell
def _(X_test, beispiel, modell, np, y_test):
    vorhersagen = modell.predict(X_test)
    beispiel(
        "Vorhersagen vergleichen",
        "Zu jedem Testbild kennen wir die richtige Antwort. Oben stehen die ersten zehn Vorhersagen, unten die richtigen Antworten. Beim vierten Bild irrt sich das Modell: Es sieht eine 8 statt einer 1.",
        'import numpy as np\n\nvorhersagen = modell.predict(X_test)\nnp.array([vorhersagen[:10], y_test[:10]])',
        np.array([vorhersagen[:10], y_test[:10]]),
    )
    return (vorhersagen,)


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Welche Schwertlilie ist das?", "jetzt"),
        mo.md("""
    Die Blumen sind aufgeteilt in `X_b_train`, `X_b_test`, `y_b_train` und `y_b_test`.

    - `blumen_modell`: eine Pipeline wie bei den Ziffern, trainiert mit den Trainingsdaten
    - `blumen_vorhersagen`: die Vorhersagen für alle Testblumen
    - `neue_art`: die Vorhersage für eine neue Blume mit den Werten 5.0, 3.4, 1.5 und 0.2

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 3“ bearbeiten, ca. 15 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(LogisticRegression, Pipeline, StandardScaler, aufteilung, loesung):
    X_b_train, X_b_test, y_b_train, y_b_test = aufteilung

    blumen_modell = Pipeline([
        ("skalierung", StandardScaler()),
        ("klassifikation", LogisticRegression(max_iter=2000)),
    ])
    blumen_modell.fit(X_b_train, y_b_train)
    blumen_vorhersagen = blumen_modell.predict(X_b_test)
    neue_art = blumen_modell.predict([[5.0, 3.4, 1.5, 0.2]])
    loesung(
        3,
        "Welche Schwertlilie ist das?",
        "Die neue Blume gehört zur Art 0, also setosa. Die doppelten Klammern bedeuten: eine Tabelle mit einer Zeile.",
        'X_b_train, X_b_test, y_b_train, y_b_test = aufteilung\n\nblumen_modell = Pipeline([\n    ("skalierung", StandardScaler()),\n    ("klassifikation", LogisticRegression(max_iter=2000)),\n])\nblumen_modell.fit(X_b_train, y_b_train)\nblumen_vorhersagen = blumen_modell.predict(X_b_test)\nneue_art = blumen_modell.predict([[5.0, 3.4, 1.5, 0.2]])\nneue_art',
        neue_art,
        nebeneinander=True,
    )
    return (
        X_b_test,
        X_b_train,
        blumen_modell,
        blumen_vorhersagen,
        neue_art,
        y_b_test,
        y_b_train,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Trefferquote und Verwechslungen

    **Accuracy** ist der Anteil der richtigen Vorhersagen. Sie sagt, wie oft das Modell richtig liegt, aber nicht, **welche** Klassen es verwechselt.

    Das zeigt die **Confusion Matrix**:

    - Zeilen: die richtigen Labels
    - Spalten: die Vorhersagen
    - Auf der Diagonale: richtige Vorhersagen
    - Neben der Diagonale: Verwechslungen
    """)
    return


@app.cell
def _(X_train, accuracy_score, beispiel, modell, vorhersagen, y_test, y_train):
    beispiel(
        "Wie oft liegt das Modell richtig?",
        "`score` rechnet dasselbe wie `accuracy_score`. Aussagekräftig ist der Wert für die Testdaten: Die Trainingsbilder kennt das Modell schon.",
        'from sklearn.metrics import accuracy_score\n\n{\n    "Training": round(modell.score(X_train, y_train), 3),\n    "Test": round(accuracy_score(y_test, vorhersagen), 3),\n}',
        {
            "Training": round(modell.score(X_train, y_train), 3),
            "Test": round(accuracy_score(y_test, vorhersagen), 3),
        },
    )
    return


@app.cell
def _(ConfusionMatrixDisplay, beispiel, vorhersagen, y_test):
    _matrix = ConfusionMatrixDisplay.from_predictions(
        y_test,
        vorhersagen,
        cmap="Blues",
        colorbar=False,
    )
    _matrix.ax_.set(
        xlabel="Vorhersage",
        ylabel="Richtiges Label",
    )
    beispiel(
        "Welche Ziffern werden verwechselt?",
        "Am häufigsten hält das Modell eine 8 für eine 1, nämlich viermal.",
        'from sklearn.metrics import ConfusionMatrixDisplay\n\nmatrix = ConfusionMatrixDisplay.from_predictions(\n    y_test,\n    vorhersagen,\n    cmap="Blues",\n    colorbar=False,\n)\nmatrix.ax_.set(\n    xlabel="Vorhersage",\n    ylabel="Richtiges Label",\n)\nmatrix.figure_',
        _matrix.figure_,
        nebeneinander=True,
    )
    return


@app.cell
def _(X_test, beispiel, np, plt, vorhersagen, y_test):
    _falsch = np.flatnonzero(vorhersagen != y_test)
    _fig, _achsen = plt.subplots(2, 5, figsize=(6, 3))
    for _ax, _i in zip(_achsen.flat, _falsch):
        _ax.imshow(X_test[_i].reshape(8, 8), cmap="gray_r")
        _ax.set_title(f"{y_test[_i]} → {vorhersagen[_i]}")
        _ax.axis("off")
    beispiel(
        "Fehler genauer ansehen",
        "`flatnonzero` liefert die Positionen, an denen Vorhersage und Label verschieden sind. Von 360 Testbildern sind es zehn. `8 → 1` heißt: richtig wäre 8, erkannt wurde 1.",
        'falsch = np.flatnonzero(vorhersagen != y_test)\nfig, achsen = plt.subplots(2, 5, figsize=(6, 3))\nfor ax, i in zip(achsen.flat, falsch):\n    ax.imshow(X_test[i].reshape(8, 8), cmap="gray_r")\n    ax.set_title(f"{y_test[i]} → {vorhersagen[i]}")\n    ax.axis("off")\nfig',
        _fig,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(4, "Wo irrt sich das Blumenmodell?", "jetzt"),
        mo.md("""
    Vergleiche `blumen_vorhersagen` mit den richtigen Antworten `y_b_test`.

    - `genauigkeit`: die Accuracy. Erwartet: ungefähr 0.93
    - `blumen_matrix`: die Confusion Matrix. Mit `display_labels=blumen.target_names` erscheinen die Namen der Arten.
    - Welche beiden Arten verwechselt das Modell?

    **Jetzt im Arbeitsheft:** Abschnitt „Übung 4“ bearbeiten, ca. 10 Minuten. Die Rückmeldung unter der Zelle zeigt, ob es stimmt.
    """),
    ])
    return


@app.cell
def _(
    ConfusionMatrixDisplay,
    accuracy_score,
    blumen,
    blumen_vorhersagen,
    loesung,
    y_b_test,
):
    _genauigkeit = accuracy_score(y_b_test, blumen_vorhersagen)
    _blumen_matrix = ConfusionMatrixDisplay.from_predictions(
        y_b_test,
        blumen_vorhersagen,
        display_labels=blumen.target_names,
        cmap="Blues",
        colorbar=False,
    )
    _blumen_matrix.ax_.set(
        title=f"Accuracy: {_genauigkeit:.1%}",
        xlabel="Vorhersage",
        ylabel="Richtige Art",
    )
    loesung(
        4,
        "Wo irrt sich das Blumenmodell?",
        "28 von 30 Blumen stimmen. Setosa erkennt das Modell immer, versicolor und virginica verwechselt es je einmal.",
        'genauigkeit = accuracy_score(y_b_test, blumen_vorhersagen)\nblumen_matrix = ConfusionMatrixDisplay.from_predictions(\n    y_b_test,\n    blumen_vorhersagen,\n    display_labels=blumen.target_names,\n    cmap="Blues",\n    colorbar=False,\n)\nblumen_matrix.ax_.set(\n    title=f"Accuracy: {genauigkeit:.1%}",\n    xlabel="Vorhersage",\n    ylabel="Richtige Art",\n)\nblumen_matrix.figure_',
        _blumen_matrix.figure_,
        nebeneinander=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Grenzen des Modells

    - Das Modell kennt nur die Ziffern 0 bis 9. Auch ein Buchstabe bekommt eine Ziffer als Antwort.
    - Es ordnet Pixelmuster zu. Was eine Zahl bedeutet, weiß es nicht.
    - Trainings- und Testbilder stammen aus derselben Sammlung. Eigene Fotos sehen anders aus: anderer Stift, anderes Licht, andere Größe.

    Ein gutes Testergebnis gilt deshalb nur für Daten, die den Trainingsdaten ähneln.
    """)
    return


@app.cell(hide_code=True)
def _(Image, ImageOps, io, np):
    def foto_vorbereiten(
        photo_bytes,
        rotation_degrees=0,
        ink_percentile=92,
        crop_padding=12,
        target_ink_size=6,
    ):
        photo = Image.open(io.BytesIO(photo_bytes)).convert("L")
        if rotation_degrees:
            photo = photo.rotate(rotation_degrees, expand=True)
        photo = ImageOps.autocontrast(photo)
        pixels = np.asarray(photo, dtype=float)
        ink = 255.0 - pixels
        ink[ink < 35] = 0
        threshold = np.percentile(ink, ink_percentile)
        mask = (ink >= threshold) & (ink > 0)
        if not mask.any():
            return np.zeros((8, 8), dtype=float)
        rows, columns = np.where(mask)
        top = max(rows.min() - crop_padding, 0)
        bottom = min(rows.max() + crop_padding + 1, pixels.shape[0])
        left = max(columns.min() - crop_padding, 0)
        right = min(columns.max() + crop_padding + 1, pixels.shape[1])
        digit = ink[top:bottom, left:right]
        digit = np.clip(digit / digit.max() * 255.0, 0, 255)
        digit_image = Image.fromarray(digit.astype("uint8"))
        width, height = digit_image.size
        scale = target_ink_size / max(width, height)
        size = (max(1, round(width * scale)), max(1, round(height * scale)))
        digit_image = digit_image.resize(size, Image.Resampling.LANCZOS)
        square = Image.new("L", (8, 8), color=0)
        square.paste(digit_image, ((8 - size[0]) // 2, (8 - size[1]) // 2))
        return np.asarray(square, dtype=float) / 255.0 * 16.0
    return (foto_vorbereiten,)


@app.cell(hide_code=True)
def _(mo):
    foto_upload = mo.ui.file(filetypes=[".png", ".jpg", ".jpeg"], kind="area", multiple=False)
    foto_drehung = mo.ui.dropdown(options=["0", "90", "180", "270"], value="0", label="Drehung in Grad")
    foto_tinte = mo.ui.slider(80, 98, value=92, step=1, label="Tintenempfindlichkeit")
    return foto_drehung, foto_tinte, foto_upload


@app.cell(hide_code=True)
def _(foto_drehung, foto_tinte, foto_upload, foto_vorbereiten, mo, modell, plt):
    if not foto_upload.value:
        _ergebnis = mo.callout(
            mo.md("Lade ein Foto mit einer dunklen Ziffer auf hellem Papier hoch."), kind="neutral"
        )
    else:
        _bild = foto_vorbereiten(
            foto_upload.value[0].contents,
            rotation_degrees=int(foto_drehung.value),
            ink_percentile=foto_tinte.value,
        )
        _wahrscheinlich = modell.predict_proba([_bild.ravel()])[0]
        _beste = _wahrscheinlich.argsort()[::-1][:3]
        _liste = "\n".join(f"- Ziffer {i}: {_wahrscheinlich[i]:.1%}" for i in _beste)
        _fig, _ax = plt.subplots(figsize=(3, 3))
        _ax.imshow(_bild, cmap="gray_r", vmin=0, vmax=16)
        _ax.set_title("Das sieht das Modell")
        _ax.axis("off")
        _ergebnis = mo.hstack(
            [mo.md(f"**Vorhersage: {_beste[0]}**\n\nDie drei wahrscheinlichsten Ziffern:\n\n{_liste}"), _fig],
            justify="start",
            gap=2,
        )
    mo.vstack([
        mo.md("""
    ## Eine eigene Ziffer ausprobieren

    Schreibe eine einzelne Ziffer dick und dunkel auf weißes Papier und fotografiere sie. Das Notebook schneidet das Foto zu und verkleinert es auf 8 × 8 Pixel. Es bleibt auf dem Rechner, auf dem das Notebook läuft.
    """),
        mo.hstack([foto_upload, mo.vstack([foto_drehung, foto_tinte])], widths=[2, 1], gap=2),
        _ergebnis,
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Häufige Stolperstellen

    - `predict` vor `fit` aufgerufen: Scikit-Learn meldet `NotFittedError`. Erst trainieren, dann vorhersagen.
    - `predict` erwartet eine Tabelle, auch bei einem einzelnen Beispiel. Deshalb zwei Klammern: `[[5.0, 3.4, 1.5, 0.2]]`.
    - Mit Trainingsdaten geprüft: Das Ergebnis sieht zu gut aus. Immer die Testdaten nehmen.
    - `train_test_split` gibt vier Teile zurück, immer in der Reihenfolge `X_train, X_test, y_train, y_test`.
    - Erst die richtigen Antworten, dann die Vorhersagen: `accuracy_score(y_test, vorhersagen)`. Vertauscht man sie in der Confusion Matrix, sind Zeilen und Spalten vertauscht.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehmen wir mit

    - Beim überwachten Lernen gehören zu jedem Beispiel Merkmale `X` und ein Label `y`.
    - Trainingsdaten zum Lernen, Testdaten zum Prüfen.
    - `fit` lernt, `predict` sagt vorher.
    - Accuracy zeigt, wie oft das Modell richtig liegt. Die Confusion Matrix zeigt, wo es sich irrt.

    **Rückblick auf acht Kurstage:** von der ersten Variablen über Funktionen und Tabellen bis zum eigenen Modell. Was möchtest du als Nächstes ausprobieren?
    """)
    return


if __name__ == "__main__":
    app.run()
