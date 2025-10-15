# Lung Cancer Survivability Prediction Pipeline

This project builds a modular data pipeline to predict lung cancer survivability using real-world medical data. It demonstrates core data engineering principles: ingestion, cleaning, transformation, model training, and evaluation — all wired into a reproducible Python workflow.

---

##  Project Structure
lung-cancer-survivability/ 
├── data/                      # Raw dataset 
├── models/                   # Saved model artifacts 
├── pipeline/                 # Modular pipeline scripts 
│   ├── ingest.py 
│   ├── clean.py 
│   ├── transform.py 
│   ├── train_model.py 
│   ├── evaluate.py 
│   └── init.py 
├── run_pipeline.py           # Orchestrates the full pipeline 
├── requirements.txt 
└── README.md


##  Pipeline Steps

1. **Ingest**: Loads raw CSV data
2. **Clean**: Standardizes column names, parses dates, calculates treatment duration
3. **Transform**: Encodes categorical features, scales numerical ones
4. **Train**: Trains an XGBoost model with class imbalance handling
5. **Evaluate**: Outputs confusion matrix, classification report, and ROC-AUC score

---

##  Sample Output

 Classification Report:
              precision    recall  f1-score   support

           0       0.78      0.52      0.63    138799
           1       0.22      0.48      0.30     39201

    accuracy                           0.51    178000
   macro avg       0.50      0.50      0.46    178000
weighted avg       0.66      0.51      0.55    178000


 ROC-AUC Score: 0.5021

---

##  How to Run

```bash
# From project root
python run_pipeline.py





