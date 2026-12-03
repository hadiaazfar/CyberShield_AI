# 🛡️ CyberShield AI

### Intelligent Cybersecurity & Threat Detection Platform

CyberShield AI is an intelligent cybersecurity platform designed to help users identify suspicious messages, analyze potentially malicious URLs, and validate phone numbers using Machine Learning, Natural Language Processing (NLP), security analysis, and Generative AI.

The platform integrates multiple cybersecurity functionalities into an interactive Streamlit dashboard, providing users with accessible threat detection, security insights, and AI-powered assistance.

## 🚀 Features

### 1. SMS Spam Detection
- Classifies SMS messages as Spam or Ham.
- Uses Natural Language Processing (NLP).
- Implements word-level and character-level TF-IDF feature extraction.
- Applies Machine Learning classification algorithms.
- Displays predictions and influential text features.

### 2. URL Threat Analysis
- Analyzes submitted URLs.
- Extracts URL and domain information.
- Checks domain reputation using available threat intelligence.
- Identifies potentially suspicious URLs.
- Provides security findings and threat verdicts.

### 3. Phone Number Analysis
- Validates phone number formats.
- Identifies country codes and regions.
- Determines phone number types where available.
- Supports community-based spam reporting.

### 4. Scan History
- Maintains records of previous security scans.
- Stores scan information for future reference.
- Provides access to previous analysis results.

### 5. AI-Powered Security Assistant
- Integrates Generative AI through the Groq API.
- Provides explanations of cybersecurity threats.
- Helps users understand common SMS scams and suspicious activities.
- Offers additional security awareness and guidance.

### 6. Interactive Security Dashboard
- Built using Streamlit.
- Provides an organized interface for all security modules.
- Displays threat detection results and analytics.
- Integrates multiple cybersecurity tools into one platform.

---

## 🧠 Machine Learning Methodology

The SMS spam detection module uses Natural Language Processing and supervised Machine Learning.

**Feature Extraction**
- Word-level TF-IDF.
- Character-level TF-IDF.

**Machine Learning Algorithms**
- Logistic Regression.
- Multinomial Naive Bayes.
- Linear Support Vector Machine (SVM).

**Model Selection Strategy**

The dataset is divided into stratified training, validation, and testing sets.

Multiple models are trained and evaluated using validation Macro-F1 scores. The best-performing model is selected using validation results, while the held-out test set is used for final evaluation.

This approach helps prevent model selection based on test-set performance.

---

## 📊 Model Evaluation

The final SMS spam detection model was evaluated using previously unseen test messages.

### Final Test Performance

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 98.97% |
| Spam Precision | 97.85% |
| Spam Recall | 93.81% |
| Spam F1-Score | 95.79% |
| Macro-F1 Score | 97.60% |

### Confusion Matrix

| Actual / Predicted | Ham | Spam |
|---|---:|---:|
| Actual Ham | 676 | 2 |
| Actual Spam | 6 | 91 |

**Total test samples:** 775

These results demonstrate strong performance on the selected dataset. Performance on real-world and evolving scam messages may differ.

---

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Dashboard | Streamlit |
| Machine Learning | Scikit-learn |
| Natural Language Processing | TF-IDF |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |
| Visualization | Matplotlib |
| Phone Validation | Phonenumbers |
| Generative AI | Groq API |
| URL Analysis | Requests |
| Testing | Pytest |

---

## 📁 Project Structure

```text
CyberShield_AI/
│
├── app.py
├── app_backup.py
├── train.py
├── url_scanner.py
├── phone_checker.py
├── scan_history.py
│
├── test_groq.py
├── test_claude.py
├── test_phone_checker.py
├── test_scan_history.py
├── test_url_scanner.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── dataset/
│   └── spam.csv
│
├── models/
│   ├── cybershield_model.joblib
│   └── cybershield_model_backup.joblib
│
├── results/
│   ├── confusion_matrix.png
│   ├── test_predictions.csv
│   └── README.txt
│
├── data/
│   └── openphish_feed.txt
│
└── .streamlit/
    ├── config.toml
    └── secrets.toml (locally configured, not committed)
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/hadiaazfar/CyberShield_AI.git
```

### 2. Navigate to the Project Directory

```bash
cd CyberShield_AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure the Groq API Key

Create a file named `.streamlit/secrets.toml` and add:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Replace the placeholder with your own API key.

**Important:** Never upload your actual API credentials or secrets.toml file to GitHub.

### 7. Run the Application

```bash
python -m streamlit run app.py
```

The Streamlit dashboard will open in your browser.

### 8. Train the Machine Learning Model (Optional)

To retrain the SMS spam detection model:

```bash
python train.py
```

Ensure the required dataset is available before training.

---

## 🧪 Testing

CyberShield AI includes automated unit tests using Pytest.

Run the complete test suite:

```bash
python -m pytest -v
```

### Test Results

**19 automated tests passed successfully.**

| Test Module | Tests Passed |
|---|---:|
| Phone Checker | 12 |
| Scan History | 3 |
| URL Scanner | 4 |
| **Total** | **19/19** |

The tests cover phone number validation, spam reporting, scan history management, URL normalization, and URL scanning functionality.

---

## ⚠️ Limitations

- Detection performance depends on the quality and coverage of the training dataset.
- New and sophisticated scams may not always be detected.
- URL reputation checks depend on available external threat intelligence.
- Phone number validity does not guarantee that a number is trustworthy.
- Generative AI responses may occasionally contain inaccurate information.
- External API functionality depends on internet connectivity and API availability.

CyberShield AI is an educational cybersecurity prototype and is not intended to replace professional cybersecurity solutions.

---

## 🔮 Future Enhancements

- Improved detection of modern phishing and scam messages.
- Support for additional languages.
- Advanced URL threat intelligence integration.
- Enhanced security analytics and reporting.
- More comprehensive AI-powered security recommendations.
- Expanded cybersecurity datasets and detection capabilities.

---

## 🎯 Project Purpose

CyberShield AI demonstrates the practical integration of Machine Learning, Natural Language Processing, Generative AI, and cybersecurity techniques into a unified interactive platform.

Its purpose is to make basic cybersecurity analysis more accessible while helping users recognize potential digital threats.

---

**CyberShield AI — Making Digital Communication Safer.**