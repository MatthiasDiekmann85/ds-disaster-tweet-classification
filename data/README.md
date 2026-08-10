# Daten

Dieses Repository enthält bewusst keine Tweet-Rohdaten.

Verwendet wurde `train.csv` aus der Kaggle-Challenge [Natural Language Processing with Disaster Tweets](https://www.kaggle.com/competitions/nlp-getting-started/data). Für eine erneute Ausführung muss die Datei über Kaggle bezogen und im Upload-Dialog des Colab-Notebooks ausgewählt werden.

Das Notebook benötigt mindestens diese Spalten:

| Spalte | Bedeutung |
| --- | --- |
| `text` | Inhalt des Tweets |
| `target` | `1` für reale Katastrophe, sonst `0` |

Der im Projekt verwendete Trainingsstand enthält 7.613 Zeilen: 4.342 mit `target=0` und 3.271 mit `target=1`. Vor der Modellierung werden Duplikate und widersprüchlich gelabelte Texte anhand von `text` und `target` bereinigt.

Die Datei `train.csv` ist über `.gitignore` von Commits ausgeschlossen.
