# 🤖 Cynbit AI Lead Intelligence Agent

An AI-powered lead qualification and intelligence system built using Python, Machine Learning, NLP, and Streamlit.

## 📌 Project Overview

Cynbit AI Lead Intelligence Agent is a hybrid AI/ML application designed to analyze customer inquiries, extract important business requirements, classify potential leads, and generate personalized response drafts.

The system combines Machine Learning predictions with rule-based business qualification to support intelligent lead prioritization.

## ✨ Key Features

- **ML-Based Classification:** Predicts lead categories using a trained Machine Learning model.
- **Information Extraction:** Extracts budget, urgency, timeline, and customer intent.
- **NLP Processing:** Uses TF-IDF-based text processing through the trained model pipeline.
- **Business Rule Engine:** Calculates lead qualification scores based on extracted information.
- **Hybrid Decision System:** Compares ML predictions with business rule predictions.
- **Manual Review:** Flags missing information or conflicting predictions for human verification.
- **Confidence Score:** Displays model prediction confidence.
- **Recommended Actions:** Suggests appropriate follow-up strategies.
- **Email Draft Generator:** Generates customer response drafts based on the final lead category.
- **Download Option:** Allows users to download generated email drafts.
- **Interactive Dashboard:** Built with Streamlit.

## ⚙️ How It Works

1. User enters a customer inquiry.
2. The system extracts budget, urgency, timeline, and intent.
3. The trained ML model generates a lead prediction.
4. The business rule engine calculates a qualification score.
5. ML and rule-based predictions are compared.
6. If predictions agree and model confidence is at least 60%, the lead receives the corresponding category.
7. Missing information, low confidence, or conflicting predictions trigger Manual Review.
8. The application generates a recommended action and customer email draft.

## 🎯 Lead Classification

| Category | Rule Score |
|---|---|
| Hot | 9 or above |
| Warm | 5–8 |
| Cold | Below 5 |
| Manual Review | Missing information or unaligned predictions |

**Important:** Hot, Warm, and Cold are business qualification categories. Manual Review is an additional human-verification outcome.

## 🧠 Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression (trained model pipeline)
- Joblib
- Regular Expressions (Regex)

## 📂 Project Structure

```text
Cynbit_AI_Lead_Intelligence/
│
├── app.py
├── requirements.txt
│
└── data/
    └── cynbit_lead_model.pkl
```

## 🚀 Installation & Setup

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Cynbit_AI_Lead_Intelligence
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## 📊 Model Integration

The application loads its trained model from:

`data/cynbit_lead_model.pkl`

The model is used for text-based lead prediction and confidence estimation.

The application also implements a separate business qualification engine using:

- Budget thresholds
- Customer urgency
- Expected project timeline
- Purchase intent

The final decision is based on both prediction outputs.

## 🧪 Testing

The application was tested with multiple customer inquiry scenarios, including:

- High-budget urgent inquiries.
- Medium-priority customer inquiries.
- Low-priority inquiries.
- Missing budget information.
- Missing customer intent.
- Missing timeline information.
- Conflicting ML and business rule predictions.

Testing focused on information extraction, classification, hybrid decision-making, and Manual Review handling.

## ⚠️ Limitations

- The current application uses predefined keyword-based extraction rules.
- Complex or differently worded customer inquiries may not be correctly interpreted.
- The model's confidence score is not a guarantee of prediction correctness.
- Business qualification thresholds are configurable prototype rules.
- Human verification is recommended before making actual sales decisions.

## 🔮 Future Improvements

- Advanced NLP-based entity and intent extraction.
- Improved handling of natural-language variations.
- CRM integration.
- Lead analytics and reporting dashboard.
- Real-world business lead dataset integration.
- Model monitoring and continuous improvement.

## 👨‍💻 Developer

**Aman Kumar**

[LinkedIn](https://www.linkedin.com/in/aman-kumar-788677378) • [GitHub](https://github.com/AmanAgrawalAI) • [Email](https://mail.google.com/mail/?view=cm&fs=1&to=amanagrawal06922@gmail.com)


Project: Cynbit AI Lead Intelligence Agent  
Version: 1.0  
Domain: Artificial Intelligence | Machine Learning | NLP | Business Intelligence

