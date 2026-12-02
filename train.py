from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix, ConfusionMatrixDisplay,
    precision_recall_curve, average_precision_score
)

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "dataset" / "spam.csv"
MODEL_DIR = ROOT / "models"
RESULT_DIR = ROOT / "results"
MODEL_DIR.mkdir(exist_ok=True)
RESULT_DIR.mkdir(exist_ok=True)
RANDOM_STATE = 42

def load_data():
    # This Kaggle/UC Irvine file uses v1 for the label and v2 for the SMS.
    raw = pd.read_csv(DATA_PATH, encoding="latin-1")
    data = raw[["v1", "v2"]].copy()
    data.columns = ["label", "message"]
    data["label"] = data["label"].astype(str).str.strip().str.lower()
    data["message"] = data["message"].astype(str).str.strip()
    data = data[data["label"].isin(["ham", "spam"])]
    data = data[data["message"].ne("")]
    data["target"] = data["label"].map({"ham": 0, "spam": 1})
    # Deduplicate on the two columns actually used by the model.
    data = data.drop_duplicates(subset=["label", "message"]).reset_index(drop=True)
    return data

def make_features():
    # Word features capture terms/phrases; character features capture spelling,
    # obfuscation and unusual character patterns.
    return FeatureUnion([
        ("word", TfidfVectorizer(
            analyzer="word", ngram_range=(1, 2),
            min_df=2, max_features=50000, sublinear_tf=True
        )),
        ("char", TfidfVectorizer(
            analyzer="char", ngram_range=(3, 5),
            min_df=2, max_features=50000, sublinear_tf=True
        ))
    ])

def make_pipeline(classifier):
    return Pipeline([
        ("features", make_features()),
        ("classifier", classifier)
    ])

def metrics(y_true, y_pred):
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "spam_precision": float(precision_score(y_true, y_pred, pos_label=1, zero_division=0)),
        "spam_recall": float(recall_score(y_true, y_pred, pos_label=1, zero_division=0)),
        "spam_f1": float(f1_score(y_true, y_pred, pos_label=1, zero_division=0)),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro", zero_division=0))
    }

def main():
    data = load_data()
    X = data["message"]
    y = data["target"]

    # 70% train, 15% validation, 15% final test. Test data is held back
    # until model selection is complete.
    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.50, random_state=RANDOM_STATE, stratify=y_temp
    )

    models = {
        "Logistic Regression": make_pipeline(
            LogisticRegression(max_iter=2000, class_weight="balanced", random_state=RANDOM_STATE)
        ),
        "Multinomial Naive Bayes": make_pipeline(
            MultinomialNB(alpha=0.5)
        ),
        "Linear SVM": make_pipeline(
            LinearSVC(class_weight="balanced", random_state=RANDOM_STATE)
        )
    }

    validation_results = {}
    fitted = {}
    for name, model in models.items():
        print(f"Training {name}...")
        model.fit(X_train, y_train)
        val_pred = model.predict(X_val)
        validation_results[name] = metrics(y_val, val_pred)
        fitted[name] = model

    # Select using validation macro-F1 (not test results).
    selected_name = max(
        validation_results,
        key=lambda name: validation_results[name]["macro_f1"]
    )
    selected_model = fitted[selected_name]

    # Evaluate exactly once on the held-out test set.
    test_pred = selected_model.predict(X_test)
    test_metrics = metrics(y_test, test_pred)
    cm = confusion_matrix(y_test, test_pred, labels=[0, 1])

    report = {
        "dataset": {
            "original_rows": int(len(pd.read_csv(DATA_PATH, encoding="latin-1"))),
            "rows_after_cleaning_and_deduplication": int(len(data)),
            "ham_count": int((y == 0).sum()),
            "spam_count": int((y == 1).sum()),
            "duplicates_removed_after_selecting_label_and_message": int(
                len(pd.read_csv(DATA_PATH, encoding="latin-1")) - len(data)
            )
        },
        "split_sizes": {
            "train": int(len(X_train)),
            "validation": int(len(X_val)),
            "test": int(len(X_test))
        },
        "validation_model_comparison": validation_results,
        "selected_model": selected_name,
        "test_metrics": test_metrics,
        "confusion_matrix_labels": ["Ham", "Spam"],
        "confusion_matrix": cm.tolist(),
        "classification_report": classification_report(
            y_test, test_pred, target_names=["Ham", "Spam"],
            output_dict=True, zero_division=0
        )
    }

    joblib.dump(
        {"model": selected_model, "model_name": selected_name,
         "label_map": {0: "Ham", 1: "Spam"}},
        MODEL_DIR / "cybershield_model.joblib"
    )
    (RESULT_DIR / "metrics.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    pd.DataFrame({
        "message": X_test.reset_index(drop=True),
        "actual": y_test.reset_index(drop=True).map({0: "Ham", 1: "Spam"}),
        "predicted": pd.Series(test_pred).map({0: "Ham", 1: "Spam"})
    }).to_csv(RESULT_DIR / "test_predictions.csv", index=False)

    # Confusion matrix plot
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["Ham", "Spam"])
    disp.plot(values_format="d")
    plt.title(f"CyberShield AI - {selected_name}")
    plt.tight_layout()
    plt.savefig(RESULT_DIR / "confusion_matrix.png", dpi=160)
    plt.close()

    print("\nDATASET:", report["dataset"])
    print("\nVALIDATION COMPARISON:")
    for name, scores in validation_results.items():
        print(name, scores)
    print("\nSELECTED:", selected_name)
    print("HELD-OUT TEST:", test_metrics)
    print("\nConfusion matrix (rows=actual, columns=predicted; Ham, Spam):\n", cm)
    print("\nSaved model to:", MODEL_DIR / "cybershield_model.joblib")
    print("Saved results to:", RESULT_DIR)

if __name__ == "__main__":
    main()
