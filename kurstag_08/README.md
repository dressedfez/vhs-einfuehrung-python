# Kurstag 8 · Maschinelles Lernen mit Scikit-Learn

[![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_08/kurstag_08_folien.py)

| Datei | Für wen? | Gestaltung |
| --- | --- | --- |
| [kurstag_08_folien.py](kurstag_08_folien.py) | Dozent / gemeinsamer Unterricht | Präsentation mit Folien, Beispielen und Lösungsvorschlägen |
| [kurstag_08_teilnehmende.py](kurstag_08_teilnehmende.py) | Teilnehmende / Nacharbeiten | Arbeitsheft mit Erklärungen, ausführbaren Beispielen, vier markierten Übungen und automatischer Rückmeldung |

Die Daten (handgeschriebene Ziffern und Schwertlilien) sind in Scikit-Learn enthalten. Ein Download ist nicht nötig.

## Ablauf

Merkmale und Labels, Trainings- und Testdaten, Pipeline mit `fit` und `predict`, Accuracy und Confusion Matrix, Grenzen des Modells und ein Versuch mit einer selbst geschriebenen Ziffer.

Die Beispiele erkennen Ziffern, die Übungen bestimmen Schwertlilien. Übung 1 (Schwertlilien kennenlernen), Übung 2 (Blumen zurücklegen), Übung 3 (Welche Schwertlilie ist das?) und Übung 4 (Wo irrt sich das Blumenmodell?) folgen jeweils direkt auf ihr Thema.

## Folien starten

Alle Befehle im Ordner `kurstag_08` ausführen. Voraussetzung ist eine installierte Version von [uv](https://docs.astral.sh/uv/). `--sandbox` installiert Scikit-Learn und Matplotlib automatisch mit.

Präsentation starten:

```sh
uvx marimo run --sandbox kurstag_08_folien.py
```

Für Live-Coding und die Folienansicht:

```sh
uvx marimo edit --sandbox kurstag_08_folien.py
```

Die Datei `layouts/kurstag_08_folien.slides.json` aktiviert das Folienlayout. Mit den Pfeiltasten blättern; **C** blendet den Code der aktuellen Zelle ein.

## Arbeitsheft für Teilnehmende

```sh
uvx marimo edit --sandbox kurstag_08_teilnehmende.py
```

Die Codezellen mit **Shift+Enter** ausführen. Die Rückmeldungen prüfen Ergebnisse und geben Hinweise. Die Folien kündigen jede Übung mit einer eigenen Folie „Jetzt Übung …“ an; die Musterlösung folgt direkt danach. Im Fotoversuch bleibt das Bild auf dem Rechner, auf dem das Notebook läuft.

## Folien als PowerPoint und Keynote

Im Ordner [Folien](Folien) liegen die Inhalte der marimo-Folien als [Kurstag_08.pptx](Folien/Kurstag_08.pptx), [Kurstag_08.key](Folien/Kurstag_08.key) und [Kurstag_08.pdf](Folien/Kurstag_08.pdf) im Stil der Kurstag-1-Präsentation. Die Übungen sind mit „Jetzt Übung 1 von 4 · im Arbeitsheft“ (orange) markiert, die Musterlösungen folgen direkt danach (grün). Die Sprechernotizen nennen den passenden Abschnitt im Arbeitsheft. Der Versuch mit der eigenen Ziffer läuft nur im Notebook.

## Frühere Fassung

Die Dateien `kurstag_08.py`, `Kurstag_08.key` und `Kurstag_08.pdf` stammen aus der früheren Kursfassung.
