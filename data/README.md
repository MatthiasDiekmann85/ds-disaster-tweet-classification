# Daten

Dieses Repository enthält bewusst keine Tweet-Rohdaten.

## Offizielle Quelle und Lizenzhinweis

- Datensatz: `train.csv` der Kaggle-Challenge [Natural Language Processing with Disaster Tweets](https://www.kaggle.com/competitions/nlp-getting-started/data)
- Anbieter: Kaggle, im Rahmen einer Getting-Started-Competition
- Bezug: nur über die Wettbewerbsseite, ein Kaggle-Konto ist erforderlich

Die Daten unterliegen den Wettbewerbsbedingungen von Kaggle. Eine Weitergabe
über diese Bedingungen hinaus ist dort nicht vorgesehen, weshalb die Datei in
diesem Repository nicht weiterverteilt wird. Vor einer eigenen Nutzung sind die
aktuellen Wettbewerbsregeln und die Kaggle-Nutzungsbedingungen zu prüfen.

## Benötigte Datei

1. Den Datensatz über die Wettbewerbsseite herunterladen.
2. `train.csv` im Upload-Dialog des Colab-Notebooks auswählen.
3. Die Datei nicht committen; `.gitignore` schließt sie aus.

## Schema

Die Analyse verwendet zwei Spalten:

| Spalte | Typ | Bedeutung |
| --- | --- | --- |
| `text` | Text | Inhalt des Tweets |
| `target` | Ganzzahl | `1` für Bezug auf ein reales Katastrophenereignis, sonst `0` |

Weitere Spalten der Wettbewerbsdatei werden von diesem Projekt nicht ausgewertet.

## Verwendeter Projektstand

Der im Projekt verwendete Trainingsstand enthält 7.613 Zeilen, davon 4.342 mit
`target=0` und 3.271 mit `target=1`. Vor der Modellierung werden Duplikate und
widersprüchlich gelabelte Texte anhand von `text` und `target` bereinigt; die
Bereinigung erfolgt vor dem stratifizierten Holdout-Split.

Aggregierte Kennzahlen des dokumentierten Laufs stehen unter
[results/metrics.json](../results/metrics.json).
