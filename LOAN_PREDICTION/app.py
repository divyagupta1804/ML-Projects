from flask import Flask, render_template, request
import warnings
warnings.filterwarnings("ignore", category=UserWarning)
import pickle
import numpy as np

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

with open('model/credit.pkl', 'rb') as file:
    loan_model = pickle.load(file)

with open('model/scaler.pkl', 'rb') as file:
    scaler = pickle.load(file)

@app.route('/predict', methods=['POST'])
def predict():
    # 1. Numeric Inputs Extract Karna
    person_age = int(request.form['person_age'])
    person_income = float(request.form['person_income'])
    person_emp_length = float(request.form['person_emp_length'])
    loan_amnt = float(request.form['loan_amnt'])
    loan_int_rate = float(request.form['loan_int_rate'])
    loan_percent_income = float(request.form['loan_percent_income'])
    cb_person_cred_hist_length = int(request.form['cb_person_cred_hist_length'])

    person_home_ownership = request.form['person_home_ownership'].strip().upper()
    loan_intent = request.form['loan_intent'].strip().upper()
    loan_grade = request.form['loan_grade'].strip().upper()
    cb_person_default_on_file = request.form['cb_person_default_on_file'].strip().upper()

    home_ownership_map = {'RENT': 0, 'MORTGAGE': 1, 'OWN': 2, 'OTHER': 3}
    loan_intent_map = {
        'PERSONAL': 0, 'EDUCATION': 1, 'MEDICAL': 2, 
        'VENTURE': 3, 'HOMEIMPROVEMENT': 4, 'DEBTCONSOLIDATION': 5
    }
    loan_grade_map = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6}
    default_on_file_map = {'N': 0, 'Y': 1}

    home_encoded = home_ownership_map.get(person_home_ownership, 0)
    intent_encoded = loan_intent_map.get(loan_intent, 0)
    grade_encoded = loan_grade_map.get(loan_grade, 0)
    default_encoded = default_on_file_map.get(cb_person_default_on_file, 0)

    input_data = np.array([[
        person_age,                  
        person_income,               
        home_encoded,                
        person_emp_length,           
        intent_encoded,              
        grade_encoded,               
        loan_amnt,                   
        loan_int_rate,               
        loan_percent_income,         
        default_encoded,             
        cb_person_cred_hist_length   
    ]])


    input_data_scaled = scaler.transform(input_data)
    prediction = loan_model.predict(input_data_scaled)

   
    if prediction[0] == 1:
        result = " Loan Application Rejected."
        status_class = "rejected"
    else:
        result = " Loan Approved successfully."
        status_class = "approved"

    return render_template('result.html', result=result, status_class=status_class)

if __name__ == '__main__':
    app.run(debug=True)