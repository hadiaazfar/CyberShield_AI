# CyberShield AI

## Intelligent Cybersecurity and Threat Detection Platform

CyberShield AI is an intelligent cybersecurity platform designed to help users identify suspicious messages, analyze potentially malicious URLs, and validate phone numbers using Machine Learning, security analysis, and Generative AI.

The platform combines multiple security features into an interactive Streamlit dashboard.

## Features

### 1. SMS Spam Detection
- Classifies SMS messages as Spam or Ham.
- Uses Natural Language Processing (NLP).
- TF-IDF feature extraction.
- Machine Learning classification.
- Displays predictions and influential text features.

### 2. URL Threat Analysis
- Analyzes submitted URLs.
- Extracts URL and domain information.
- Checks domain reputation using available threat information.
- Identifies potentially suspicious URLs.
- Provides security findings and threat verdicts.

### 3. Phone Number Analysis
- Validates phone number formats.
- Identifies country codes and regions.
- Provides phone number type information where available.

### 4. Scan History
- Maintains records of previous security scans.
- Allows users to review earlier analysis results.

### 5. AI-Powered Security Assistance
- Integrates Generative AI through the Groq API.
- Provides additional explanations and security guidance.

### 6. Security Dashboard
- Interactive Streamlit interface.
- Organized security analysis modules.
- Displays detection results and analytics.

## Machine Learning Methodology

The SMS detection module uses:

- Natural Language Processing.
- Word-level and character-level TF-IDF.
- Logistic Regression.
- Multinomial Naive Bayes.
- Linear Support Vector Machine (SVM).

The training pipeline uses stratified training, validation, and testing datasets.

The final model is selected using validation macro-F1 rather than test-set performance.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Dashboard | Streamlit |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |
| Visualization | Matplotlib |
| Phone Validation | Phonenumbers |
| Generative AI | Groq API |
| URL Analysis | Requests |

## Project Structure

```text
CyberShield_AI/
|
|-- app.py
|-- train.py
|-- url_scanner.py
|-- phone_checker.py
|-- scan_history.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- dataset/
|-- models/
|-- results/
|-- data/
|-- .streamlit/
```

## Installation and Setup

### 1. Create a Virtual Environment

```powershell
python -m venv venv
```

### 2. Activate the Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure the API Key

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never upload your actual API key to GitHub.

### 5. Run the Application

```powershell
python -m streamlit run app.py
```

### 6. Train the Machine Learning Model

If you need to retrain the SMS detection model:

```powershell
python train.py
```

Ensure the required SMS dataset is available in the expected dataset location before training.

## Model Evaluation

The SMS detection model is evaluated using:

- Accuracy
- Spam Precision
- Spam Recall
- Spam F1-Score
- Macro-F1 Score
- Confusion Matrix

Evaluation results are saved in the results directory.

## Limitations

- Detection performance depends on training dataset quality.
- New and sophisticated scams may not always be detected.
- URL reputation checks depend on available external threat information.
- Phone number validity does not establish whether a number is trustworthy.
- Generative AI explanations may occasionally be inaccurate.

CyberShield AI is an educational cybersecurity prototype and is not a replacement for professional security tools.

## Future Enhancements

- Improved detection of modern phishing and scam messages.
- Support for additional languages.
- Advanced URL threat intelligence.
- Enhanced security analytics.
- More comprehensive AI-powered security recommendations.

## Project Purpose

CyberShield AI demonstrates the practical integration of Machine Learning, Natural Language Processing, Generative AI, and cybersecurity techniques into a unified interactive application.

---

**CyberShield AI - Making Digital Communication Safer.**
## Model Evaluation

CyberShield AI evaluates multiple machine learning algorithms for SMS spam detection:

- Logistic Regression
- Multinomial Naive Bayes
- Linear Support Vector Machine (SVM)

The final model is selected using validation Macro F1-score.

### Final Test Performance

| Metric | Score |
|---|---:|
| Accuracy | 98.97% |
| Spam Precision | 97.85% |
| Spam Recall | 93.81% |
| Spam F1-score | 95.79% |
| Macro F1-score | 97.60% |

### Confusion Matrix

| | Predicted Ham | Predicted Spam |
|---|---:|---:|
| Actual Ham | 676 | 2 |
| Actual Spam | 6 | 91 |

The model was evaluated on 775 previously unseen test messages.

These results demonstrate strong performance on the selected dataset. Actual performance on new and evolving scams may differ.