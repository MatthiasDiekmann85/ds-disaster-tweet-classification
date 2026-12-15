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
├── .python-version
├── pyproject.toml
└── uv.lock
```

Das Notebook ist der vollständig ausgeführte finale Projektstand. Rohdaten und zeilenweise Vorhersagen sind aus Lizenz- und Datenschutzgründen nicht enthalten.

## Ausführen

Die Versionsausgabe im finalen Colab-Notebook belegt Python und vier Kernbibliotheken. Für Matplotlib enthält die Ausgabe keine Versionsnummer.

| Komponente | Version | Herkunft |
| --- | --- | --- |
| Python | 3.12.12 | belegt |
| NumPy | 2.0.2 | belegt |
| pandas | 2.2.2 | belegt |
| scikit-learn | 1.6.1 | belegt |
| NLTK | 3.9.1 | belegt |
| Matplotlib | 3.10.0 | Näherung |

uv installiert Python 3.12.12 in seiner gemeinsamen Ablage und erstellt die Projektumgebung aus dem Lockfile.

```bash
uv python install 3.12.12
uv sync --locked
```

Den lokalen Jupyter-Kernel registrieren und die Lesetests ausführen.

```bash
uv run --locked python -m ipykernel install --user --name ds-nlp-projekt --display-name "DS NLP Projekt (Python 3.12.12)"
uv run --locked python -B -m unittest discover -s tests -v
```

Die erste Codezelle verwendet `google.colab.files` für die Dateiauswahl. Für einen vollständigen Lauf in Colab benötigt NLTK die Ressourcen `punkt`, `punkt_tab`, `stopwords`, `wordnet` und `omw-1.4`.

1. Eine Kopie des Notebooks in Google Colab öffnen.
2. Den offiziellen Kaggle-Datensatz herunterladen.
3. Beim Datei-Dialog `train.csv` auswählen.
4. Alle Zellen von oben nach unten ausführen.

Hinweise zur Datenquelle stehen unter [data/README.md](data/README.md). Das Notebook benötigt mindestens die Spalten `text` und `target`.

## Datenquelle

Verwendet wurde `train.csv` aus der Kaggle-Challenge [Natural Language Processing with Disaster Tweets](https://www.kaggle.com/competitions/nlp-getting-started). Der Trainingsstand umfasst 7.613 Tweets mit 4.342 negativen und 3.271 positiven Labels.

Die Daten unterliegen den Wettbewerbsbedingungen von Kaggle, die keine Weitergabe vorsehen. Deshalb enthält dieses Repository die Rohdaten nicht. Bezugsweg, Schema und der verwendete Projektstand sind in [data/README.md](data/README.md) dokumentiert.

## Grenzen

- Kurze Tweets liefern oft zu wenig Kontext; Begriffe wie *fire* oder *explosion* können wörtlich oder metaphorisch gemeint sein.
- Der Recall-Fokus reduziert False Negatives, erzeugt aber mehr Fehlalarme.
- Die Schwellenwahl erfüllt ein vorab definiertes Recall-Ziel, ersetzt jedoch keine fachliche Kostenmatrix oder Kalibrierungsanalyse.
