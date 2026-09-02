# Disaster Tweet Classification

![Tests](https://github.com/MatthiasDiekmann85/disaster-tweet-classification/actions/workflows/tests.yml/badge.svg)

Dieses NLP-Projekt klassifiziert englischsprachige Tweets danach, ob sie sich auf ein reales Katastrophenereignis beziehen (`target=1`) oder nicht (`target=0`). Der Schwerpunkt liegt auf einer nachvollziehbaren, leakage-armen Modellierung und auf hohem Recall für die positive Klasse, damit möglichst wenige echte Katastrophenmeldungen übersehen werden.

## Ergebnis

Das finale Modell kombiniert Word-Bigrams als Bag-of-Words-Repräsentation mit logistischer Regression. Hyperparameter und Entscheidungsschwelle wurden ausschließlich auf den Trainingsdaten per stratifizierter Cross-Validation beziehungsweise Out-of-Fold-Vorhersagen bestimmt. Der Holdout-Split wurde einmalig für den Abschlusscheck verwendet.

| Metrik auf dem Holdout-Set | Wert |
| --- | ---: |
| Recall, `target=1` | **0,8213** |
| Precision, `target=1` | 0,6469 |
| F1-Score, `target=1` | 0,7238 |
| Accuracy | 0,7328 |
| False Negatives / True Positives | 114 / 524 |

Der niedrigere Klassifikationsschwellwert von `0,3268` erreicht das festgelegte Recall-Ziel von mindestens `0,80`. Der bewusste Preis dafür sind zusätzliche False Positives. Die vollständigen aggregierten Werte stehen unter [results](results/).

![Out-of-Fold Confusion Matrix der Baseline bei Standardschwelle 0,5](results/confusion_matrix_oof_baseline.png)

*Die Grafik zeigt die Out-of-Fold-Baseline bei Schwelle 0,5. Das oben berichtete Holdout-Ergebnis verwendet die ausschließlich auf OOF-Daten gewählte Schwelle 0,3268.*

## Methodik

1. Datenqualität prüfen und identische beziehungsweise widersprüchlich gelabelte Texte vor dem Split bereinigen.
2. Reproduzierbaren, stratifizierten 80/20-Holdout-Split mit Seed 42 erzeugen.
3. Tweets minimal normalisieren, URLs, Mentions und Hashtags als Signal erhalten sowie Stopwörter und Lemmatisierung anwenden.
4. Bag of Words und TF-IDF auf Wort- und Zeichenebene per fünfteiliger Cross-Validation vergleichen.
5. Multinomial Naive Bayes und logistische Regression unter derselben Validierungsstrategie vergleichen.
6. Logistische Regression per Grid Search optimieren und die Entscheidungsschwelle mit Out-of-Fold-Wahrscheinlichkeiten festlegen.
7. Das finale Setup genau einmal auf dem unberührten Holdout-Set bewerten.

## Projektstruktur

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml
├── LICENSE
├── notebooks/
│   └── nlp_disaster_tweets.ipynb
├── data/
│   └── README.md
├── results/
│   ├── metrics.json
│   ├── classification_report_holdout.txt
│   ├── confusion_matrix_holdout.csv
│   └── weitere aggregierte Modellvergleiche
├── tests/
│   └── test_repository_contract.py
└── requirements.txt
```

Das Notebook ist der vollständig ausgeführte finale Projektstand aus Google Colab. Private Kursunterlagen, Arbeitsstände, Bewertungsfeedback, Rohdaten und zeilenweise Vorhersagen sind bewusst nicht Teil dieses öffentlichen Projektordners.

Für die Portfolio-Fassung wurden ausschließlich ein kursinterner Download-Link und sieben gespeicherte Tabellenausgaben mit einzelnen Tweets beziehungsweise zeilenweisen Vorhersagen entfernt. Analysecode, Ausführungszähler, aggregierte Ergebnisse und Modellentscheidungen entsprechen dem finalen Projektstand.

## Ausführen

Die reproduzierbare Referenzumgebung des finalen Runs war Python 3.12.12 mit den in [requirements.txt](requirements.txt) dokumentierten Kernbibliotheken.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Das Notebook verwendet die Colab-Dateiauswahl. Für eine erneute Ausführung:

1. Das Notebook in Google Colab öffnen.
2. Den offiziellen Kaggle-Datensatz herunterladen.
3. Beim Datei-Dialog `train.csv` auswählen.
4. Alle Zellen von oben nach unten ausführen.

Hinweise zur Datenquelle stehen unter [data/README.md](data/README.md). Das Notebook benötigt mindestens die Spalten `text` und `target`.

## Datenquelle

Verwendet wurde der Datensatz der Kaggle-Challenge [Natural Language Processing with Disaster Tweets](https://www.kaggle.com/competitions/nlp-getting-started). Die Daten werden in diesem Repository nicht weiterverteilt.

## Grenzen

- Kurze Tweets liefern oft zu wenig Kontext; Begriffe wie *fire* oder *explosion* können wörtlich oder metaphorisch gemeint sein.
- Der Recall-Fokus reduziert False Negatives, erzeugt aber mehr Fehlalarme.
- Die Schwellenwahl erfüllt ein vorab definiertes Recall-Ziel, ersetzt jedoch keine fachliche Kostenmatrix oder Kalibrierungsanalyse.
- Das Notebook bildet den finalen Colab-Projektstand ab und ist noch kein produktiver Inferenzdienst.
