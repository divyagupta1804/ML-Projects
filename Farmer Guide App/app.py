from flask import Flask,render_template,request

app=Flask(__name__)

import pickle
import numpy as np

crop_model=pickle.load(open("models/crop_model.pkl","rb"))
crop_scaler=pickle.load(open("models/crop_scaler.pkl","rb"))
crop_encoder=pickle.load(open("models/crop_label_encoder.pkl","rb"))

fertilizer_model=pickle.load(open("models/fertilizer_model.pkl","rb"))
fertilizer_scaler=pickle.load(open("models/fertilizer_scaler.pkl","rb"))
fertilizer_encoder=pickle.load(open("models/fertilizer_label_encoder.pkl","rb"))


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/crop")
def crop_page():
    return render_template("crop.html")

@app.route("/fertilizer")
def fertilizer_page():
    return render_template("fertilizer.html")

@app.route("/predict_crop",methods=["POST"])
def predict_crop():

    data=[
        float(request.form["N"]),
        float(request.form["P"]),
        float(request.form["K"]),
        float(request.form["temperature"]),
        float(request.form["humidity"]),
        float(request.form["ph"]),
        float(request.form["rainfall"]),

    ]
    scaled_data = crop_scaler.transform([data])

    prediction = crop_model.predict(scaled_data)    

    crop_ans = crop_encoder.inverse_transform(prediction)[0]
    return render_template("result.html", 
                           crop_prediction=crop_ans,
                            fertilizer_prediction="")


@app.route("/predict_fertilizer", methods=["POST"])
def predict_fertilizer():
    data = [
        float(request.form["Temperature"]),
        float(request.form["Moisture"]),
        float(request.form["Rainfall"]),
        float(request.form["PH"]),
        float(request.form["Nitrogen"]),
        float(request.form["Phosphorus"]),
        float(request.form["Potassium"]),
        float(request.form["Carbon"]),
        int(request.form["Soil"]),
        int(request.form["Crop"])
    ]

    scaled_data = fertilizer_scaler.transform([data])
    prediction = fertilizer_model.predict(scaled_data)    
    fertilizer_ans = fertilizer_encoder.inverse_transform(prediction)[0]
        
    return render_template("result.html", 
                        crop_prediction="",
                        fertilizer_prediction=fertilizer_ans)
if __name__ == "__main__":
    app.run(debug=True)

