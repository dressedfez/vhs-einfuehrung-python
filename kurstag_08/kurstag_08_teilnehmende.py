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
    # Kurstag 8 · Mein Arbeitsheft zum maschinellen Lernen

    **Daten · Modell · Vorhersage**

    Dieses Arbeitsheft begleitet die Folien. Lies die kurzen Erklärungen, führe die Beispiele aus und bearbeite die vier Übungen. Die Musterlösungen werden im Unterricht besprochen und stehen in der Folienpräsentation.

    ## So arbeitest du mit dem Notebook

    - Im Ordner `kurstag_08` starten: `uvx marimo edit --sandbox kurstag_08_teilnehmende.py`. `--sandbox` installiert Scikit-Learn automatisch mit.
    - Eine Codezelle mit **Shift+Enter** ausführen.
    - Erst überlegen, was herauskommen müsste, dann ausführen und vergleichen.
    - **Neutral:** Aufgabe noch offen · **Orange:** Hinweis beachten · **Grün:** Prüfung bestanden.
    - Die vorgegebenen Antwortvariablen in den Übungszellen beibehalten, damit die Rückmeldung sie findet.

    In den Beispielen erkennen wir **Ziffern**, in den Übungen bestimmst du **Schwertlilien**. Die Schritte sind dieselben.

    Zu zweit: Eine Person tippt, die andere erklärt. Regelmäßig wechseln. Deine Änderungen werden in dieser Datei gespeichert; für einen frischen Start vorher eine Kopie anlegen.
    """)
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
    ## Überwachtes Lernen

    Beim überwachten Lernen kennen wir zu jedem Trainingsbeispiel die richtige Antwort.

    - **`X`** enthält die Merkmale: eine Zeile je Beispiel, eine Spalte je Merkmal.
    - **`y`** enthält die richtigen Antworten, die Labels.
    - Das **Modell** lernt, von `X` auf `y` zu schließen.

    Die Namen `X` und `y` sind in Scikit-Learn üblich. Das große `X` erinnert an eine ganze Tabelle, das kleine `y` an eine einzelne Spalte.
    """)
    return


@app.cell
def _():
    import io

    import matplotlib.pyplot as plt
    import numpy as np
    from PIL import Image, ImageOps
    from sklearn.datasets import load_digits, load_iris
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, confusion_matrix
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler
    return (
        ConfusionMatrixDisplay,
        Image,
        ImageOps,
        LogisticRegression,
        Pipeline,
        StandardScaler,
        accuracy_score,
        confusion_matrix,
        io,
        load_digits,
        load_iris,
        np,
        plt,
        train_test_split,
    )


@app.cell
def _(load_digits):
    digits = load_digits()
    X = digits.data
    y = digits.target
    X.shape
    return X, digits, y


@app.cell
def _(digits, plt, y):
    _fig, _achsen = plt.subplots(2, 5, figsize=(6, 3))
    for _ax, _bild, _label in zip(_achsen.flat, digits.images, y):
        _ax.imshow(_bild, cmap="gray_r")
        _ax.set_title(f"Label {_label}")
        _ax.axis("off")
    _fig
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
def _(digits):
    _bild = digits.images[0]
    _bild.astype(int)
    return


@app.cell
def _(X):
    X[0].astype(int)
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(1, "Schwertlilien kennenlernen"),
        mo.md("""
    Neue Daten: 150 Schwertlilien (englisch *iris*) aus drei Arten. Gemessen wurden Länge und Breite der Kelch- und Blütenblätter in cm. `blumen = load_iris()` ist genauso aufgebaut wie `digits`.

    - `merkmale`: die gemessenen Werte
    - `arten`: die richtigen Arten als Zahlen 0, 1 und 2
    - `groesse`: Anzahl der Blumen und der Merkmale. Erwartet: `(150, 4)`

    Führe zuerst die Zelle mit den Daten aus und ersetze dann `None`.
    """),
    ])
    return


@app.cell
def _(load_iris):
    blumen = load_iris()
    # Die ersten drei Blumen: Kelchblatt Länge, Breite, Blütenblatt Länge, Breite
    blumen.data[:3]
    return (blumen,)


@app.cell
def _():
    merkmale = None  # Hole hier die gemessenen Werte aus blumen.
    arten = None  # Hole hier die richtigen Arten aus blumen.
    groesse = None  # Bestimme hier Anzahl der Blumen und Merkmale.
    groesse
    return arten, groesse, merkmale


@app.cell(hide_code=True)
def _(arten, blumen, groesse, merkmale, np, pruefhinweis):
    _merkmale_ok = np.array_equal(merkmale, blumen.data) if merkmale is not None else False
    _arten_ok = np.array_equal(arten, blumen.target) if arten is not None else False
    _groesse_ok = isinstance(groesse, tuple) and groesse == (150, 4)
    pruefhinweis(
        None
        if merkmale is None and arten is None and groesse is None
        else bool(_merkmale_ok and _arten_ok and _groesse_ok),
        "Übung 1 · Schwertlilien kennenlernen",
        "Schau dir an, wie oben `X` und `y` aus `digits` entstehen. `shape` gehört an die Tabelle mit den Merkmalen.",
    )
    return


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
def _(X, train_test_split, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    {"Training": len(X_train), "Test": len(X_test)}
    return X_test, X_train, y_test, y_train


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(2, "Blumen zurücklegen"),
        mo.md("""
    Die Merkmale heißen ab jetzt `X_blumen`, die Arten `y_blumen`.

    - `aufteilung`: das Ergebnis von `train_test_split` mit 20 % Testdaten
    - Alle drei Arten sollen gleichmäßig verteilt sein. Verwende `random_state=42`.
    - Erwartet: 120 Blumen zum Trainieren, 30 zum Testen

    `X_blumen` und `y_blumen` sind schon vorbereitet, auch wenn Übung 1 noch offen ist. Ersetze `None`.
    """),
    ])
    return


@app.cell(hide_code=True)
def _(blumen):
    X_blumen, y_blumen = blumen.data, blumen.target
    return X_blumen, y_blumen


@app.cell
def _():
    aufteilung = None  # Rufe hier train_test_split auf.
    aufteilung
    return (aufteilung,)


@app.cell(hide_code=True)
def _(X_blumen, aufteilung, np, pruefhinweis, train_test_split, y_blumen):
    _soll = train_test_split(
        X_blumen, y_blumen, test_size=0.2, stratify=y_blumen, random_state=42
    )
    _richtig = (
        isinstance(aufteilung, (list, tuple))
        and len(aufteilung) == 4
        and all(np.array_equal(ist, soll) for ist, soll in zip(aufteilung, _soll))
    )
    pruefhinweis(
        None if aufteilung is None else _richtig,
        "Übung 2 · Blumen zurücklegen",
        "Sind Merkmale und Arten in dieser Reihenfolge übergeben? Prüfe dann `test_size`, `stratify` mit den Arten der Blumen und `random_state=42`.",
    )
    return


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
def _(LogisticRegression, Pipeline, StandardScaler, X_test, X_train, y_train):
    modell = Pipeline([
        ("skalierung", StandardScaler()),
        ("klassifikation", LogisticRegression(max_iter=2000)),
    ])
    modell.fit(X_train, y_train)
    modell.predict(X_test[:5])
    return (modell,)


@app.cell
def _(X_test, modell, np, y_test):
    vorhersagen = modell.predict(X_test)
    np.array([vorhersagen[:10], y_test[:10]])
    return (vorhersagen,)


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(3, "Welche Schwertlilie ist das?"),
        mo.md("""
    Die Blumen sind aufgeteilt in `X_b_train`, `X_b_test`, `y_b_train` und `y_b_test`.

    - `blumen_modell`: eine Pipeline wie bei den Ziffern, trainiert mit den Trainingsdaten
    - `blumen_vorhersagen`: die Vorhersagen für alle Testblumen
    - `neue_art`: die Vorhersage für eine neue Blume mit den Werten 5.0, 3.4, 1.5 und 0.2

    Die vier Teile sind schon vorbereitet, auch wenn Übung 2 noch offen ist. Ersetze `None` und ergänze den Kommentar.
    """),
    ])
    return


@app.cell(hide_code=True)
def _(X_blumen, train_test_split, y_blumen):
    X_b_train, X_b_test, y_b_train, y_b_test = train_test_split(
        X_blumen, y_blumen, test_size=0.2, stratify=y_blumen, random_state=42
    )
    return X_b_test, X_b_train, y_b_test, y_b_train


@app.cell
def _():
    blumen_modell = None  # Baue hier die Pipeline.
    # Trainiere hier das Modell mit fit.
    blumen_vorhersagen = None  # Sage hier die Arten der Testblumen vorher.
    neue_art = None  # Sage hier die Art der neuen Blume vorher.
    neue_art
    return blumen_modell, blumen_vorhersagen, neue_art


@app.cell(hide_code=True)
def _(
    Pipeline,
    X_b_test,
    blumen_modell,
    blumen_vorhersagen,
    neue_art,
    np,
    pruefhinweis,
):
    _offen = blumen_modell is None and blumen_vorhersagen is None and neue_art is None
    _modell_ok = isinstance(blumen_modell, Pipeline) and hasattr(blumen_modell, "classes_")
    _vorhersagen_ok = (
        _modell_ok
        and blumen_vorhersagen is not None
        and np.array_equal(blumen_vorhersagen, blumen_modell.predict(X_b_test))
    )
    _neu_ok = neue_art is not None and np.array_equal(np.ravel(neue_art), [0])
    pruefhinweis(
        None if _offen else bool(_modell_ok and _vorhersagen_ok and _neu_ok),
        "Übung 3 · Welche Schwertlilie ist das?",
        "Reihenfolge: Pipeline bauen, mit `X_b_train` und `y_b_train` trainieren, dann `X_b_test` vorhersagen. Auch eine einzelne Blume braucht doppelte eckige Klammern.",
    )
    return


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
def _(X_train, accuracy_score, modell, vorhersagen, y_test, y_train):
    {
        "Training": round(modell.score(X_train, y_train), 3),
        "Test": round(accuracy_score(y_test, vorhersagen), 3),
    }
    return


@app.cell
def _(ConfusionMatrixDisplay, vorhersagen, y_test):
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
    _matrix.figure_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Fehler genauer ansehen

    Über jedem Bild steht erst das richtige Label, dann die Vorhersage. Hättest du die Ziffern erkannt?
    """)
    return


@app.cell
def _(X_test, np, plt, vorhersagen, y_test):
    _falsch = np.flatnonzero(vorhersagen != y_test)
    _fig, _achsen = plt.subplots(2, 5, figsize=(6, 3))
    for _ax, _i in zip(_achsen.flat, _falsch):
        _ax.imshow(X_test[_i].reshape(8, 8), cmap="gray_r")
        _ax.set_title(f"{y_test[_i]} → {vorhersagen[_i]}")
        _ax.axis("off")
    _fig
    return


@app.cell(hide_code=True)
def _(mo, uebung_kopf):
    mo.vstack([
        uebung_kopf(4, "Wo irrt sich das Blumenmodell?"),
        mo.md("""
    Vergleiche `blumen_vorhersagen` mit den richtigen Antworten `y_b_test`.

    - `genauigkeit`: die Accuracy. Erwartet: ungefähr 0.93
    - `blumen_matrix`: die Confusion Matrix. Mit `display_labels=blumen.target_names` erscheinen die Namen der Arten.
    - Welche beiden Arten verwechselt das Modell?

    Löse zuerst Übung 3, denn hier brauchst du `blumen_vorhersagen`. Ersetze dann `None`.
    """),
    ])
    return


@app.cell
def _():
    genauigkeit = None  # Berechne hier die Accuracy.
    blumen_matrix = None  # Erzeuge hier die Confusion Matrix.
    genauigkeit
    return blumen_matrix, genauigkeit


@app.cell(hide_code=True)
def _(
    ConfusionMatrixDisplay,
    accuracy_score,
    blumen_matrix,
    blumen_vorhersagen,
    confusion_matrix,
    genauigkeit,
    mo,
    np,
    pruefhinweis,
    y_b_test,
):
    _genau_ok = _matrix_ok = False
    if blumen_vorhersagen is not None:
        if isinstance(genauigkeit, float):
            _genau_ok = abs(genauigkeit - accuracy_score(y_b_test, blumen_vorhersagen)) < 0.006
        _soll = confusion_matrix(y_b_test, blumen_vorhersagen)
        _matrix_ok = isinstance(blumen_matrix, ConfusionMatrixDisplay) and np.array_equal(
            blumen_matrix.confusion_matrix, _soll
        )
    _hinweis = pruefhinweis(
        None if genauigkeit is None and blumen_matrix is None else bool(_genau_ok and _matrix_ok),
        "Übung 4 · Wo irrt sich das Blumenmodell?",
        "Beide Funktionen bekommen zuerst die richtigen Antworten, dann die Vorhersagen. Die Matrix entsteht mit `ConfusionMatrixDisplay.from_predictions`.",
    )
    if isinstance(blumen_matrix, ConfusionMatrixDisplay):
        _hinweis = mo.vstack([_hinweis, blumen_matrix.figure_])
    _hinweis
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
    ## Selbst experimentieren · Zusatzteil

    - Trainiere mit weniger Ziffern, zum Beispiel mit `X_train[:100]` und `y_train[:100]`. Wie verändert sich die Accuracy für die Testdaten?
    - Verwende nur die ersten beiden Merkmale der Blumen: `X_b_train[:, :2]` und `X_b_test[:, :2]`. Reichen die Kelchblätter aus?
    - Zeichne wie in Kurstag 7 ein Streudiagramm mit Länge und Breite der Blütenblätter. Mit `c=y_blumen` färbst du die Punkte nach Art. Siehst du, welche Arten schwer zu trennen sind?
    """)
    return


@app.cell
def _(X_train):
    # Platz für deine Experimente
    X_train[:100].shape
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Das nehme ich mit

    - Beim überwachten Lernen gehören zu jedem Beispiel Merkmale `X` und ein Label `y`.
    - Trainingsdaten zum Lernen, Testdaten zum Prüfen.
    - `fit` lernt, `predict` sagt vorher.
    - Accuracy zeigt, wie oft das Modell richtig liegt. Die Confusion Matrix zeigt, wo es sich irrt.

    **Rückblick auf acht Kurstage:** von der ersten Variablen über Funktionen und Tabellen bis zum eigenen Modell. Was möchtest du als Nächstes ausprobieren?
    """)
    return


if __name__ == "__main__":
    app.run()
