# 🏥 HealthAI — Personalized Healthcare Recommendation System

> A production-grade ML-powered healthcare recommendation system built with Python & Streamlit.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red?logo=streamlit)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4-orange?logo=scikit-learn)](https://scikit-learn.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📋 Project Overview

This project implements a **Personalized Healthcare Recommendation System** using state-of-the-art ML/AI techniques. It provides tailored health recommendations based on patient data including symptoms, vitals, and demographic information.

### 🌟 Key Features

| Feature | Description |
|---------|-------------|
| 🔐 JWT Auth | Secure login/registration with role-based access (Admin, Analyst, User) |
| 🧠 Hybrid ML | Combines Content-Based + Collaborative Filtering |
| 📊 3 ML Models | Random Forest + Gradient Boosting + Neural Network (MLP) |
| 🔬 Data Augmentation | SMOTE-like oversampling + Gaussian noise injection |
| 💬 Sentiment Analysis | TextBlob NLP on user feedback |
| 📈 Analytics | Interactive Plotly dashboards with deep insights |
| 🎨 Dark UI | Professional healthcare-grade dark theme |

---

## 🏗️ Architecture

```
healthcare_recommendation_system/
├── app.py                          # Main Streamlit entry point + router
├── requirements.txt                # Python dependencies
├── .streamlit/
│   └── config.toml                 # Streamlit dark theme config
├── pages/
│   ├── login_page.py               # JWT Authentication UI
│   ├── dashboard.py                # KPI dashboard + charts
│   ├── recommendation.py           # Core recommendation engine UI
│   ├── analytics.py                # Deep analytics + charts
│   ├── profile.py                  # User profile + history
│   └── admin.py                    # Admin panel (Admin/Analyst only)
├── models/
│   └── recommendation_engine.py    # All ML models:
│                                   #   - ContentBasedRecommender (TF-IDF)
│                                   #   - CollaborativeFilteringRecommender (KNN)
│                                   #   - RiskPredictionModel (RF + GB + MLP)
│                                   #   - DiseasePredictionModel (RF)
│                                   #   - SentimentAnalyzer (TextBlob)
│                                   #   - HealthcareRecommendationEngine (Hybrid)
└── utils/
    ├── auth.py                     # JWT + bcrypt authentication
    └── data_utils.py               # Dataset generation, augmentation, preprocessing
```

---

## 🤖 ML Models & Algorithms

### 1. Content-Based Filtering
- **Algorithm**: TF-IDF Vectorization (bigrams) + Cosine Similarity
- **Input**: Patient symptoms text
- **Output**: Top-N most similar diseases
- **Vectorizer**: `TfidfVectorizer(ngram_range=(1,2), max_features=500)`

### 2. Collaborative Filtering
- **Algorithm**: K-Nearest Neighbors (KNN) + Rule-based fallback
- **Input**: Patient demographic profile (age, gender, risk level)
- **Output**: Diseases common among similar patient profiles
- **Metric**: Cosine similarity

### 3. Risk Prediction (Ensemble)
- **Models**: Random Forest + Gradient Boosting + MLP Neural Network
- **Ensemble**: Average of predicted probabilities
- **Features**: age, systolic_bp, diastolic_bp, cholesterol, bmi, gender, smoking_status
- **Output**: Low/Moderate/High risk with per-class probabilities

### 4. Sentiment Analysis (NLP)
- **Library**: TextBlob
- **Output**: Sentiment (Positive/Neutral/Negative) + polarity + subjectivity scores

### 5. Hybrid Recommender
- Content-Based score × 0.6 + Collaborative score × 0.4

---

## 📊 Dataset

The system generates a realistic synthetic healthcare dataset with **data augmentation**:

| Column | Description |
|--------|-------------|
| `patient_id` | Unique patient identifier |
| `age` | Patient age (18–90) |
| `gender` | Male / Female |
| `bp` | Blood pressure string (e.g., "130/85") |
| `systolic_bp` | Systolic blood pressure (mmHg) |
| `diastolic_bp` | Diastolic blood pressure (mmHg) |
| `cholesterol` | Total cholesterol (mg/dL) |
| `bmi` | Body Mass Index |
| `smoking_status` | Never / Former / Current |
| `disease` | Diagnosed cardiovascular disease |
| `symptoms` | Comma-separated symptom list |
| `risk` | Low / Moderate / High |
| `risk_score` | Numeric risk score (0–8) |
| `age_scaled` | StandardScaler normalized age |
| `bp_scaled` | StandardScaler normalized systolic BP |
| `chol_scaled` | StandardScaler normalized cholesterol |

### Data Augmentation Techniques
1. **Gaussian Noise Injection**: Adds random noise (5% of std) to numeric features
2. **Minority Class Oversampling**: SMOTE-like resampling for underrepresented diseases
3. **Label-preserving Perturbation**: Augments features while keeping disease labels intact

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.10 or higher
- pip

### Step 1: Clone the repository
```bash
git clone https://github.com/yourusername/healthcare-recommendation-system.git
cd healthcare-recommendation-system
```

### Step 2: Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download NLTK data (for TextBlob)
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('averaged_perceptron_tagger')"
```

### Step 5: Run the application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 🔑 Default Credentials

| Username | Password | Role |
|----------|----------|------|
| `admin` | `admin123` | Admin |
| `analyst` | `analyst123` | Analyst |
| `demo` | `demo123` | User |

---

## 📱 Pages & Features

### 🏠 Dashboard
- KPI metrics (total records, high-risk count, diseases)
- Disease distribution bar chart
- Risk level donut chart
- Age vs. cholesterol scatter plot
- Blood pressure violin plots
- ML model accuracy display
- Dataset preview

### 🔬 Recommendations
- Patient input form (demographics + vitals + symptoms)
- Risk gauge meter with confidence
- Ensemble model predictions
- Hybrid disease recommendations with confidence bars
- Personalized lifestyle/diet/medication/monitoring plans
- Sentiment analysis on user feedback

### 📊 Analytics
- Filterable data (age range, gender, risk level)
- Age histogram by risk
- Disease × gender heatmap
- Cholesterol box plots
- BP scatter plot with reference lines
- Sunburst: Risk → Disease hierarchy
- Smoking status vs risk
- Feature correlation heatmap
- Feature importance chart

### 👤 Profile
- Profile information editor
- Full recommendation history (last 50)
- Password change functionality
- Session information

### ⚙️ Admin Panel (Admin/Analyst only)
- User management table
- Create new users
- Dataset statistics & class balance
- Missing value detection
- Model performance monitoring
- Model retraining button
- Data explorer with filters
- Dataset download (CSV)

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| **Framework** | Streamlit 1.32 |
| **ML Models** | scikit-learn (RF, GB, KNN, MLP, TF-IDF) |
| **NLP** | TextBlob, NLTK |
| **Data** | Pandas, NumPy |
| **Visualization** | Plotly (Express + Graph Objects) |
| **Auth** | PyJWT, bcrypt |
| **Augmentation** | Custom SMOTE-like + Gaussian noise |

---

## 🔮 Future Enhancements

- [ ] Real-time data streaming with Apache Kafka
- [ ] Integration with EHR (Electronic Health Records) APIs
- [ ] SHAP explanations for model interpretability
- [ ] Multi-language support
- [ ] Mobile-responsive PWA
- [ ] GPU-accelerated deep learning models

---

## ⚕️ Disclaimer

> **This system is for educational and research purposes only. It does not constitute medical advice. Always consult a qualified healthcare professional before making any health decisions.**

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 👨‍💻 Author

Built with ❤️ using Python, Streamlit & scikit-learn.

*Perfect for ML portfolios, resume projects, and healthcare AI demonstrations.*
