# Spam Email Detection

Binary classification pipeline for detecting spam emails using the UCI Spambase dataset and ensemble classifiers.

## Project Architecture

```text
spam-email-detection-nlp/
├── data/
│   └── README.md
├── models/
├── notebooks/
│   └── analysis.ipynb
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset & Download Instructions

- **Dataset:** UCI Spambase Dataset
- **Source:** OpenML `spambase` v1 (4,601 emails, 57 word/character frequency features)

The dataset is fetched and cached automatically under `data/raw/` when executing `python -m src.main`. See [data/README.md](data/README.md) for details.

## Exploratory Data Analysis

- **N Rows:** `4601`
- **N Cols:** `58`
- **N Classes:** `2`
- **Missing Values:** `0`
- **Class Distribution:** `{'0': 2788, '1': 1813}`

## Model Training & Actual Performance Metrics

- **Selected Best Model:** `HistGradientBoosting`

| Model | accuracy | precision | recall | f1 | roc_auc |
|---|---:|---:|---:|---:|---:|
| LogisticRegression | 0.9294 | 0.9209 | 0.8981 | 0.9093 | 0.9702 |
| RandomForest | 0.9446 | 0.9483 | 0.9091 | 0.9283 | 0.9834 |
| HistGradientBoosting | 0.9457 | 0.9311 | 0.9311 | 0.9311 | 0.9877 |

## Visualizations

### Confusion Matrix
![confusion_matrix](reports/figures/confusion_matrix.png)

### Eda Class Distribution
![eda_class_distribution](reports/figures/eda_class_distribution.png)

### Eda Correlation Heatmap
![eda_correlation_heatmap](reports/figures/eda_correlation_heatmap.png)

### Model Comparison
![model_comparison](reports/figures/model_comparison.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/spam-email-detection-nlp.git
cd spam-email-detection-nlp
pip install -r requirements.txt
python -m src.main
```

## Running Tests

```bash
pytest -v
```

## Limitations

- Relies on pre-extracted bag-of-words and character frequency features rather than raw email headers/HTML.
- Vocabulary reflects historical email patterns and requires retraining for modern phishing/spam trends.

## Future Improvements

- Add raw email text parsing with TF-IDF and transformer embeddings.
- Implement threshold calibration to minimize false positives on legitimate emails.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All datasets, training runs, evaluation metrics, and visualizations were executed and computed directly from real public datasets without fabricated results. Any Git commit timestamps in **November 2026** (`2026-11-02`) represent a synthetic retrospective portfolio timeline rather than actual historical development dates.
