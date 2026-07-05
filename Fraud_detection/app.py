from flask import Flask, render_template, request
import warnings
warnings.filterwarnings("ignore", category=UserWarning)
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

with open('model/model.pkl', 'rb') as file:
    credit = pickle.load(file)

with open('model/scaler.pkl', 'rb') as file:
    scaler = pickle.load(file)

@app.route('/predict', methods=['POST'])
def predict():
    
    Transaction_Amount = float(request.form['Transaction_Amount'])
    Previous_Fraudulent_Transactions = float(request.form['Previous_Fraudulent_Transactions']) 
    Account_Age = float(request.form['Account_Age']) 
    Number_of_Transactions_Last_24H = int(request.form['Number_of_Transactions_Last_24H'])   
    
    Transaction_Type = request.form['Transaction_Type'].strip().lower()
    Device_Used = request.form['Device_Used'].strip().lower()
    Payment_Method = request.form['Payment_Method'].strip().lower()


    Transaction_ID = request.form['Transaction_ID'].strip() 
    User_ID = request.form['User_ID'].strip()               
    Time_of_Transaction = float(request.form['Time_of_Transaction']) 
    Location = request.form['Location'].strip().lower()

    Transaction_type_map = {
        'atm withdrawal': 0,
        'bill payment': 1,
        'pos payment': 2,
        'bank transfer': 3,
        'online purchase': 4
    }
    
    Device_Used_map = {
        'mobile': 0,
        'desktop': 1,
        'tablet': 2
    }
    
    Payment_Method_map = {
        'credit card': 0,
        'debit card': 1,
        'upi': 2,
        'net banking': 3,
        'invalid method': 4
    }


    Transaction_Type_encoded = Transaction_type_map.get(Transaction_Type, 0)
    Device_Used_encoded = Device_Used_map.get(Device_Used, 0)
    Payment_Method_encoded = Payment_Method_map.get(Payment_Method, 0)

    input_data = np.array([[
         Transaction_Amount,
         Transaction_Type_encoded,
         Device_Used_encoded,
         Previous_Fraudulent_Transactions,
         Account_Age,
         Number_of_Transactions_Last_24H,
         Payment_Method_encoded,
         Transaction_ID,
         User_ID,
         Time_of_Transaction,
         Location
    ]])

    input_data_scaled = scaler.transform(input_data)
    prediction = credit.predict(input_data_scaled)

    if prediction[0] == 1:
        result = "Fraudulent Transaction"
    else:
        result = "Normal Transaction"

    return render_template('result.html', result=result)


if __name__ == '__main__':
    app.run(debug=True)