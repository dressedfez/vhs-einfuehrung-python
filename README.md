# Python für Daten und KI

Ein Einführungskurs der Volkshochschule Dresden. Die acht Termine führen von den
ersten Python-Programmen über Datenanalyse bis zu Visualisierung und
maschinellem Lernen.

## Kursmaterialien für acht Termine

Jeder Kurstag hat Folien für den gemeinsamen Unterricht und ein Arbeitsheft für
die Teilnehmenden. Die jeweiligen README-Dateien enthalten Startanleitungen.

| Termin | Schwerpunkt | Folien | Arbeitsheft |
| --- | --- | --- | --- |
| 1 | Python, uv, marimo, Variablen und Datentypen | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_01/kurstag_01_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_01/kurstag_01_teilnehmende.py) |
| 2 | Bedingungen, Schleifen, interaktive Elemente, Listen und Dictionaries | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_02/kurstag_02_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_02/kurstag_02_teilnehmende.py) |
| 3 | Funktionen, Parameter, Rückgabewerte, `map` und `filter` | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_03/kurstag_03_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_03/kurstag_03_teilnehmende.py) |
| 4 | Klassen, Module und Packages; Fehlermeldungen lesen | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_03/kurstag_03_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_03/kurstag_03_teilnehmende.py) |
| 5 | Pandas I: Tabellen laden, prüfen, auswählen und filtern | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_05/kurstag_05_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_05/kurstag_05_teilnehmende.py) |
| 6 | Pandas II: fehlende Werte, Berechnungen, Gruppierungen und Pivot-Tabellen | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_06/kurstag_06_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_06/kurstag_06_teilnehmende.py) · [Datenbereinigungsübung](kurstag_06/datenbereinigung_uebung.md) |
| 7 | Visualisierung und Datenprojekt | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_07/kurstag_07_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_07/kurstag_07_teilnehmende.py) |
| 8 | Maschinelles Lernen mit Scikit-Learn | [![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_08/kurstag_08_folien.py) | [![Arbeitsheft in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_08/kurstag_08_teilnehmende.py) |

Über das molab-Symbol lassen sich die Notebooks ohne Installation im Browser auf
[molab](https://molab.marimo.io), der Cloud-Umgebung von marimo, öffnen.
molab zeigt immer den Stand auf GitHub (Branch `main`). Notebooks, die Dateien
oder Pakete aus dem Kursordner laden (z. B. `kursverwaltung` an Kurstag 3),
laufen auf molab nur eingeschränkt.


## Werkzeuge

Der Kurs verwendet [uv](https://docs.astral.sh/uv/) für Python und Pakete sowie
[marimo](https://docs.marimo.io) als reaktives Notebook. Wenn marimo installiert
ist, startet `marimo run` die Folienpräsentation im Browser; `marimo edit` öffnet
das Notebook zum Bearbeiten und für Live-Coding. Die jeweilige README enthält
den passenden Befehl.

## Installation und Start

uv lässt sich unter Windows, macOS und Linux installieren. Die offizielle
Anleitung mit den Befehlen für alle Betriebssysteme steht hier:
[uv installieren](https://docs.astral.sh/uv/getting-started/installation/).

Danach legt man ein eigenes uv-Projekt an und fügt marimo in der Kursversion
hinzu:

```sh
uv init mein-pythonkurs
cd mein-pythonkurs
uv add marimo
```

Eine einzelne marimo-Datei bearbeiten oder als App starten:

```sh
uv run marimo edit kurstag_01_teilnehmende.py   # Notebook bearbeiten
uv run marimo run kurstag_01_folien.py          # als App bzw. Präsentation starten
```

Ein ganzes Verzeichnis öffnen:

```sh
uv run marimo edit         # Dateiübersicht des aktuellen Verzeichnisses im Browser
uv run marimo run kurstag_01   # alle Notebooks im Verzeichnis kurstag_01 als Apps starten
```
