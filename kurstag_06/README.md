# Kurstag 6 · Pandas II: Daten bereinigen und auswerten

[![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_06/kurstag_06_folien.py)

| Datei | Für wen? | Gestaltung |
| --- | --- | --- |
| [kurstag_06_folien.py](kurstag_06_folien.py) | Dozent / gemeinsamer Unterricht | Präsentation mit Folien, Beispielen und Lösungsvorschlägen |
| [kurstag_06_teilnehmende.py](kurstag_06_teilnehmende.py) | Teilnehmende / Nacharbeiten | Arbeitsheft mit Erklärungen, ausführbaren Beispielen, vier markierten Übungen und automatischer Rückmeldung |

Die Beispieldaten liegen in `online_shop_verkaufsdaten.xlsx` im selben Ordner.

## Ablauf

Fehlende Werte, neue Spalten, Aggregationen, `groupby`, Häufigkeiten, `pivot` und `pivot_table`.

Übung 1 (Lückenhafte Fahrtdaten), Übung 2 (Wie schnell waren die Räder?), Übung 3 (Räder und Stationen vergleichen) und Übung 4 (Kilometer auf einen Blick) folgen jeweils direkt auf ihr Thema. Alle vier spielen bei einer ausgedachten Fahrradvermietung.

Grundlagen wie `loc` und Filter stehen in [Kurstag 5](../kurstag_05/README.md); hier gibt es dazu nur eine kurze Erinnerungsfolie.

## Folien starten

Alle Befehle im Ordner `kurstag_06` ausführen. Voraussetzung ist eine installierte Version von [uv](https://docs.astral.sh/uv/). `--sandbox` installiert Pandas und openpyxl automatisch mit.

Präsentation starten:

```sh
uvx marimo run --sandbox kurstag_06_folien.py
```

Für Live-Coding und die Folienansicht:

```sh
uvx marimo edit --sandbox kurstag_06_folien.py
```

Die Datei `layouts/kurstag_06_folien.slides.json` aktiviert das Folienlayout. Mit den Pfeiltasten blättern; **C** blendet den Code der aktuellen Zelle ein.

## Arbeitsheft für Teilnehmende

```sh
uvx marimo edit --sandbox kurstag_06_teilnehmende.py
```

Die Codezellen mit **Shift+Enter** ausführen. Die Rückmeldungen prüfen Ergebnisse und geben Hinweise, ohne einen bestimmten Lösungsweg vorzuschreiben. Die Folien kündigen jede Übung mit einer eigenen Folie „Jetzt Übung …“ an; die Musterlösung folgt direkt danach.

## Folien als PowerPoint und Keynote

Im Ordner [Folien](Folien) liegen die Inhalte der marimo-Folien als [Kurstag_06.pptx](Folien/Kurstag_06.pptx), [Kurstag_06.key](Folien/Kurstag_06.key) und [Kurstag_06.pdf](Folien/Kurstag_06.pdf) im Stil der Kurstag-1-Präsentation. Die Übungen sind mit „Jetzt Übung 1 von 4 · im Arbeitsheft“ (orange) markiert, die Musterlösungen folgen direkt danach (grün). Die Sprechernotizen nennen den passenden Abschnitt im Arbeitsheft.

## Frühere Fassung

Die Dateien `kurstag_06.py`, `Kurstag_06.key` und `Kurstag_06.pdf` stammen aus der früheren Kursfassung. Maschinelles Lernen behandelt jetzt [Kurstag 8](../kurstag_08/README.md).
