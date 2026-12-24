# Kurstag 7 · Daten visualisieren

[![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_07/kurstag_07_folien.py)

| Datei | Für wen? | Gestaltung |
| --- | --- | --- |
| [kurstag_07_folien.py](kurstag_07_folien.py) | Dozent / gemeinsamer Unterricht | Präsentation mit Folien, Beispielen und Lösungsvorschlägen |
| [kurstag_07_teilnehmende.py](kurstag_07_teilnehmende.py) | Teilnehmende / Nacharbeiten | Arbeitsheft mit Erklärungen, ausführbaren Beispielen, vier markierten Übungen und automatischer Rückmeldung |

Die Verkaufsdaten aus Kurstag 5 und 6 liegen als Kopie in `data/online_shop_verkaufsdaten.xlsx`.

## Ablauf

Diagrammtyp zur Frage wählen, Figure und Axes, Linien, Balken, Histogramm, Boxplot mit Seaborn, Streudiagramm, interaktive Diagramme mit Plotly und Auswahlfelder.

Übung 1 (Zwei Wochen im Freibad), Übung 2 (Sonne, Wolken oder Regen?), Übung 3 (Je wärmer, desto voller?) und Übung 4 (Das Freibad zum Anklicken) folgen jeweils direkt auf ihr Thema. Alle vier spielen in einem ausgedachten Freibad. Ein Datenprojekt mit den Verkaufsdaten steht als Zusatzteil am Ende des Arbeitshefts.

## Folien starten

Alle Befehle im Ordner `kurstag_07` ausführen. Voraussetzung ist eine installierte Version von [uv](https://docs.astral.sh/uv/). `--sandbox` installiert Pandas, Matplotlib, Seaborn und Plotly automatisch mit.

Präsentation starten:

```sh
uvx marimo run --sandbox kurstag_07_folien.py
```

Für Live-Coding und die Folienansicht:

```sh
uvx marimo edit --sandbox kurstag_07_folien.py
```

Die Datei `layouts/kurstag_07_folien.slides.json` aktiviert das Folienlayout. Mit den Pfeiltasten blättern; **C** blendet den Code der aktuellen Zelle ein.

## Arbeitsheft für Teilnehmende

```sh
uvx marimo edit --sandbox kurstag_07_teilnehmende.py
```

Die Codezellen mit **Shift+Enter** ausführen. Die Rückmeldungen prüfen Ergebnisse und geben Hinweise. Die Folien kündigen jede Übung mit einer eigenen Folie „Jetzt Übung …“ an; die Musterlösung folgt direkt danach.

## Folien als PowerPoint und Keynote

Im Ordner [Folien](Folien) liegen die Inhalte der marimo-Folien als [Kurstag_07.pptx](Folien/Kurstag_07.pptx), [Kurstag_07.key](Folien/Kurstag_07.key) und [Kurstag_07.pdf](Folien/Kurstag_07.pdf) im Stil der Kurstag-1-Präsentation. Die Übungen sind mit „Jetzt Übung 1 von 4 · im Arbeitsheft“ (orange) markiert, die Musterlösungen folgen direkt danach (grün). Die Sprechernotizen nennen den passenden Abschnitt im Arbeitsheft. Die Plotly-Diagramme sind hier nur Bilder, interaktiv sind sie im Notebook.

## Frühere Fassung

Die Dateien `kurstag_07.py`, `Kurstag_07.key` und `Kurstag_07.pdf` stammen aus der früheren Kursfassung.
