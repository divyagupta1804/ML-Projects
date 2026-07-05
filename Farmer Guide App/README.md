# 🌾 Farmer Guider App

# Project description

Farmer Guider App ek Machine Learning powered Flask web application hai jo farmers ko unke soil  aur environment ke mutabik sahi **Crop** aur **Fertilizer** recommend karti hai. Iska maqsad farming ko zyada efficient aur profitable banana hai.

## 🚀 Features

- **Crop Recommendation:** Nitrogen, Phosphorus, Potassium (NPK), Temperature, Humidity, pH aur Rainfall ke basis par batata hai ki kaunsi fasal sabse best rahegi.
- **Fertilizer Prediction:** Soil Type, Crop Type aur baki environmental factors ko analyze karke sahi fertilizer suggest karta hai taaki yield badh sake.
- **Interactive UI:** Simple aur clean web forms hain jo desktop aur mobile dono par aaram se chalte hain.

## 🛠️ Tech Stack Used

- **Frontend:** HTML, CSS
- **Backend:** Flask (Python Web Framework)
- **Machine Learning:** - Scikit-Learn
  - RandomForestClassifier (95%+ Accuracy)
  - StandardScaler & LabelEncoder (Data Preprocessing)
- **Model Storage:** Pickle (`.pkl` files)

## 📂 Project Structure

```text
├── models/
│   ├── crop_model.pkl
│   ├── crop_scaler.pkl
│   ├── crop_label_encoder.pkl
│   ├── fertilizer_model.pkl
│   ├── fertilizer_scaler.pkl
│   └── fertilizer_label_encoder.pkl
├── templates/
│   ├── index.html         # Homepage
│   ├── crop.html          # Crop form
│   ├── fertilizer.html    # Fertilizer form
│   ├── result.html        # Crop result
│   └── result1.html       # Fertilizer result
├── app.py                 # Main Flask Application
├── requirements.txt       # Project Dependencies
└── README.md              # Documentation


⚙️ Installation & Setup Guide

Is project ko apne local system par chalane ke liye neeche diye gaye steps follow karein:
1. Repository ko Clone karein
Bash

git clone [https://github.com/your-username/farmer-guider-app.git](https://github.com/your-username/farmer-guider-app.git)
cd farmer-guider-app

2. Virtual Environment Banayein (Recommended)
Bash

# Windows ke liye:
python -m venv venv
venv\Scripts\activate

# Mac/Linux ke liye:
python3 -m venv venv
source venv/bin/activate

3. Required Libraries Install Karein
Bash

pip install -r requirements.txt

4. Application Run Karein
Bash

python app.py

Ab apna browser kholein aur is URL par jayein: http://127.0.0.1:5000/
📊 Dataset & ML Approach

    Crop Model: Ise Kaggle ke Crop Recommendation Dataset par train kiya gaya hai. Isme RandomForestClassifier use hua hai jo highly accurate predictions deta hai.

    Fertilizer Model: Ye model soil ke current NPK levels aur moisture ko dekh kar batata hai ki zameen mein kis cheez ki kami hai aur kaunsa fertilizer daalna chahiye.

🎯 Future Enhancements

    🌦️ Weather API Integration: Real-time temperature aur rainfall data automatic fetch karne ke liye.

    🗣️ Multilingual Support: Hindi, Punjabi, aur baaki regional languages ka support taaki farmers ise aaram se samajh sakein.

    🍂 Plant Disease Detection: Ek naya feature jahan fasal ki photo upload karke bimari ka pata lagaya ja sake (using Computer Vision).

👤 Author

    Name: Divya