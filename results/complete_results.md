
# CyberShield AI
## Machine Learning Model Evaluation Report

### 1. Project Overview
CyberShield AI is an intelligent cybersecurity platform designed to detect suspicious SMS messages using Machine Learning.

### 2. Dataset Information
- Original dataset records: 5,578
- Records after cleaning: 5,164
- Duplicate records removed: 414
- Ham messages: 4,518
- Spam messages: 646
- Training samples: 3,614
- Validation samples: 775
- Testing samples: 775

### 3. Models Evaluated
Three Machine Learning algorithms were compared:
- Logistic Regression
- Multinomial Naive Bayes
- Linear Support Vector Machine (SVM)

The final model was selected using validation Macro F1-score.

### 4. Final Model
Selected algorithm: Logistic Regression

### 5. Test Dataset Performance

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 98.97% |
| Spam Precision | 97.85% |
| Spam Recall | 93.81% |
| Spam F1-score | 95.79% |
| Macro F1-score | 97.60% |

### 6. Confusion Matrix

| Actual / Predicted | Ham | Spam |
|---|---:|---:|
| Ham | 676 | 2 |
| Spam | 6 | 91 |

- True Negatives: 676
- False Positives: 2
- False Negatives: 6
- True Positives: 91

### 7. Model Comparison (Validation Results)

| Model | Accuracy | Spam Precision | Spam Recall | Spam F1 |
|---|---:|---:|---:|---:|
| Logistic Regression | 99.61% | 97.96% | 98.97% | 98.46% |
| Multinomial Naive Bayes | 98.32% | 100% | 86.60% | 92.82% |
| Linear SVM | 99.61% | 98.96% | 97.94% | 98.45% |

### 8. Conclusion
Logistic Regression achieved 98.97% accuracy on the held-out test dataset. It was selected based on its highest validation Macro F1-score among the evaluated models.

The results demonstrate strong performance in distinguishing legitimate messages from spam messages.

### 9. Results Files
- metrics.json
- confusion_matrix.png
- test_predictions.csv

**Note:** These metrics represent evaluation on a held-out test dataset. Individual live demonstrations are separate from these evaluation results.
