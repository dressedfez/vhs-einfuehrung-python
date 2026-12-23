# Kurstag 5 · Pandas I: Tabellen laden und filtern

[![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_05/kurstag_05_folien.py)

| Datei | Für wen? | Gestaltung |
| --- | --- | --- |
| [kurstag_05_folien.py](kurstag_05_folien.py) | Dozent / gemeinsamer Unterricht | Präsentation mit Folien, Beispielen und Lösungsvorschlägen |
| [kurstag_05_teilnehmende.py](kurstag_05_teilnehmende.py) | Teilnehmende / Nacharbeiten | Arbeitsheft mit Erklärungen, ausführbaren Beispielen, zwei markierten Übungen und automatischer Rückmeldung |

Die Beispieldaten liegen in `online_shop_verkaufsdaten.xlsx` im selben Ordner.

## Ablauf

Series und DataFrame, Tabellen laden und prüfen, Spalten auswählen, `loc` und `iloc`, Zeilen mit einer oder mehreren Bedingungen filtern, interaktive Auswahlfelder, Auswahl speichern.

Übung 1 (Wandertouren ansehen) und Übung 2 (Passende Touren finden) folgen jeweils direkt auf ihr Thema und nutzen eine eigene kleine Tabelle.

Weiter geht es in [Kurstag 6](../kurstag_06/README.md) mit fehlenden Werten, neuen Spalten und Gruppen.

## Folien starten

Alle Befehle im Ordner `kurstag_05` ausführen. Voraussetzung ist eine installierte Version von [uv](https://docs.astral.sh/uv/). `--sandbox` installiert Pandas und openpyxl automatisch mit.

Präsentation starten:

```sh
uvx marimo run --sandbox kurstag_05_folien.py
```

Für Live-Coding und die Folienansicht:

```sh
uvx marimo edit --sandbox kurstag_05_folien.py
```

Die Datei `layouts/kurstag_05_folien.slides.json` aktiviert das Folienlayout. Mit den Pfeiltasten blättern; **C** blendet den Code der aktuellen Zelle ein.

## Arbeitsheft für Teilnehmende

```sh
uvx marimo edit --sandbox kurstag_05_teilnehmende.py
```

Die Codezellen mit **Shift+Enter** ausführen. Die Rückmeldungen prüfen Ergebnisse und geben Hinweise, ohne einen bestimmten Lösungsweg vorzuschreiben. Die Folien kündigen jede Übung mit einer eigenen Folie „Jetzt Übung …“ an; die Musterlösung folgt direkt danach.

## Folien als PowerPoint und Keynote

Im Ordner [Folien](Folien) liegen die Inhalte der marimo-Folien als [Kurstag_05.pptx](Folien/Kurstag_05.pptx), [Kurstag_05.key](Folien/Kurstag_05.key) und [Kurstag_05.pdf](Folien/Kurstag_05.pdf) im Stil der Kurstag-1-Präsentation. Die Übungen sind mit „Jetzt Übung 1 von 2 · im Arbeitsheft“ (orange) markiert, die Musterlösungen folgen direkt danach (grün). Die Sprechernotizen nennen den passenden Abschnitt im Arbeitsheft.

## Frühere Fassung

Die Dateien `kurstag_05.py`, `Kurstag_05.key` und `Kurstag_05.pdf` stammen aus der früheren Kursfassung. Visualisierung behandelt jetzt [Kurstag 7](../kurstag_07/README.md).
