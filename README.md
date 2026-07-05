# 🚀 Machine Learning Projects Portfolio

Welcome to my Machine Learning portfolio repository. This repository contains three independent end-to-end Machine Learning applications built using Python, Flask, and Scikit-Learn.

---

## 📂 Portfolio Overview

This repository includes the following projects:
1. **🌾 Farmer Guider App:** Agriculture-focused recommendation system.
2. **🛡️ Fraud Detection System:** Security-focused financial anomaly detector.
3. **💰 Loan Prediction System:** Finance-focused credit risk assessment tool.

---

## 🌾 1. Farmer Guider App

### 📝 Description
Farmer Guider App ek Machine Learning powered Flask web application hai jo farmers ko unke soil aur environment ke mutabik sahi **Crop** aur **Fertilizer** recommend karti hai. Iska maqsad farming ko zyada efficient, smart aur profitable banana hai.

### 🚀 Key Features
- **Crop Recommendation:** Nitrogen (N), Phosphorus (P), Potassium (K), Temperature, Humidity, pH aur Rainfall ke basis par best crop suggest karta hai.
- **Fertilizer Prediction:** Soil Type, Crop Type aur environmental factors ko analyze karke sahi fertilizer batata hai taaki yield badh sake.

### 🛠️ Tech Stack
- Flask, Scikit-Learn (RandomForestClassifier), StandardScaler, LabelEncoder, HTML5, CSS3, Bootstrap.

---

## 🛡️ 2. Fraud Detection System

### 📝 Description
Yeh ek advanced Machine Learning system hai jo financial transactions ko real-time mein monitor karta hai aur fraudulent (fraud) activities ko detect karta hai. Yeh application banking aur online payment sectors ke liye bohot crucial hai.

### 🚀 Key Features
- **Highly Imbalanced Data Handling:** Fraud datasets kafi imbalanced hote hain, isme SMOTE (Synthetic Minority Over-sampling Technique) ya class-weight adjustment ka use kiya gaya hai.
- **Anomaly Detection:** Har transaction ke patterns, amount, aur frequency ko check karke instantly alert generate karta hai.

### 🛠️ Tech Stack
- Python, Pandas, Scikit-Learn (Logistic Regression / XGBoost / Random Forest), Seaborn (for data visualization).

---

## 💰 3. Loan Prediction System

### 📝 Description
Loan Prediction System ek automation tool hai jo banks ko yeh decide karne mein madad karta hai ki kisi applicant ko loan dena chahiye ya nahi. Yeh applicant ki financial profile aur past credit history ko evaluate karta hai.

### 🚀 Key Features
- **Credit Risk Assessment:** Applicant ki Income, Education, Marital Status, Loan Amount, aur Credit History ke basis par loan approval status (`Approved` or `Rejected`) predict karta hai.
- **Fast Processing:** Manual verification ke time ko bacha kar instantly result provide karta hai.

### 🛠️ Tech Stack
- Flask (for Deployment), Scikit-Learn (Decision Trees / Support Vector Machines), NumPy, Pandas.

---

## 📂 Project Structure
```text
├── 1_farmer_guider_app/
│   ├── models/            # Crop & Fertilizer .pkl models
│   ├── templates/         # HTML UI files
│   └── app.py             # Flask Web Server
├── 2_fraud_detection/
│   ├── notebooks/         # Data Analysis & Model Training Jupyter Notebooks
│   └── dataset/           # Transaction data (CSV)
├── 3_loan_prediction/
│   ├── templates/         # UI forms for applicant data
│   └── app.py             # Flask Web Server
├── requirements.txt       # Combined Project Dependencies
└── README.md              # Main Documentation

⚙️ Installation & Setup Guide

Is repository ke projects ko local system par chalane ke liye steps:
1. Repository ko Clone karein
Bash

git clone [https://github.com/your-username/ml-portfolio.git](https://github.com/your-username/ml-portfolio.git)
cd ml-portfolio

2. Virtual Environment Banayein
Bash

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

3. All Dependencies Install Karein
Bash

pip install -r requirements.txt

4. Project Run Kaise Karein

    Farmer Guider App: cd 1_farmer_guider_app && python app.py

    Loan Prediction App: cd 3_loan_prediction && python app.py

👤 Author
Name: Divya