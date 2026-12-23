# Kurstag 4 · Klassen, Module und Packages

[![Folien in marimo öffnen](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/dressedfez/vhs-einfuehrung-python/blob/main/kurstag_04/kurstag_04_folien.py)

Für Kurstag 4 gibt es zwei aufbereitete Notebooks:

| Datei | Für wen? | Gestaltung |
| --- | --- | --- |
| [kurstag_04_folien.py](kurstag_04_folien.py) | Dozent / gemeinsamer Unterricht | Präsentation mit Folien, Beispielen und Lösungsvorschlägen |
| [kurstag_04_teilnehmende.py](kurstag_04_teilnehmende.py) | Teilnehmende / Nacharbeiten | Arbeitsheft mit Erklärungen, ausführbaren Beispielen, drei markierten Übungen und automatischer Rückmeldung |

Kurstag 4 setzt Kurstag 3 fort. Die beiden Packages `simple_math_package` und `kursverwaltung` werden als Beispiele für Importe und Modulaufbau verwendet. Das frühere Pandas-Material aus diesem Ordner liegt jetzt in [archiv/kurstag_04_pandas_alt](../archiv/kurstag_04_pandas_alt/README.md).

## Ablauf

Mit „Klassen und Objekte“ beginnen, dann Vererbung, Polymorphismus und Komposition, danach Module und Packages und zum Schluss „Fehlermeldungen lesen“. Übung 1 (Einkaufswagen mit Budget), Übung 2 (Reisezeiten vergleichen) und Übung 3 (Fehler finden) folgen jeweils direkt auf ihr Thema. Tiefe Vererbungsbeispiele bleiben Zusatzstoff.


Folien und Arbeitsheft zeigen zwei lokale Abbildungen aus `public/`: `KlassendiagrammKurs.png` zeigt die Klasse `Kurs` mit Attributen und Methoden und das Objekt `python_kurs` als Instanz; `KlassendiagrammVererbung.png` zeigt `Student` und `Dozent` als Unterklassen von `Person` (ist ein) und einen `Kurs`, der einen `Dozent` als Kursleitung hat (hat ein). Beide Diagramme passen zu den Klassen in Folien und Arbeitsheft; die `.drawio`-Dateien daneben lassen sich mit draw.io bearbeiten.

## Folien als PowerPoint und Keynote

Im Ordner [Folien](Folien) liegen dieselben Inhalte als [Kurstag_04.pptx](Folien/Kurstag_04.pptx), [Kurstag_04.key](Folien/Kurstag_04.key) und [Kurstag_04.pdf](Folien/Kurstag_04.pdf) im Stil der Kurstag-1-Präsentation. Die Übungen sind wie in den marimo-Folien mit „Jetzt Übung 1 von 3 · im Arbeitsheft“ (orange) markiert, die Musterlösungen folgen direkt danach (grün). Die Sprechernotizen enthalten Zeiten und Hinweise zum Arbeitsheft.

## Folien starten

Alle Befehle im Ordner `kurstag_04` ausführen. Voraussetzung ist eine installierte Version von [uv](https://docs.astral.sh/).

Präsentation starten:

```sh
uvx marimo run kurstag_04_folien.py
```

Für Live-Coding und die Folienansicht:

```sh
uvx marimo edit kurstag_04_folien.py
```

Die Datei `layouts/kurstag_04_folien.slides.json` aktiviert das Folienlayout. Falls nötig, in der App-Vorschau das Layout **Slides** auswählen. Mit den Pfeiltasten blättern; **C** blendet den Code der aktuellen Zelle ein. Jedes Beispiel steht auf einer eigenen Folie.

## Arbeitsheft für Teilnehmende

Im Ordner `kurstag_04` starten:

```sh
uvx marimo edit kurstag_04_teilnehmende.py
```

Die Codezellen mit **Shift+Enter** ausführen. Die drei Übungen behandeln Methoden, die den Zustand eines Objekts verändern, Polymorphismus und Duck Typing sowie das Lesen von Fehlermeldungen. In Übung 3 ist die Codezelle absichtlich zuerst rot. Die Rückmeldungen prüfen Ergebnisse und geben Hinweise, ohne einen bestimmten Lösungsweg vorzuschreiben. Die Folien kündigen jede Übung mit einer eigenen Folie „Jetzt Übung …“ an; die Musterlösung folgt direkt danach.

Die Module `simple_math_package` und `kursverwaltung` lassen sich aus dem Arbeitsheft importieren, wenn der Startbefehl im Ordner `kurstag_04` ausgeführt wird.

## HTML zum Weitergeben

```sh
uvx marimo export html kurstag_04_folien.py -o kurstag_04_folien.html
uvx marimo export html kurstag_04_teilnehmende.py -o kurstag_04_teilnehmende.html
```

Der statische Export enthält die Textinhalte und berechneten Beispiele. Für das erneute Ausführen von Python die laufende marimo-Anwendung verwenden.
