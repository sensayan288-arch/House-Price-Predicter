from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open('house_price_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    features = [
        int(request.form['area']),
        int(request.form['bedrooms']),
        int(request.form['bathrooms']),
        int(request.form['stories']),
        1 if request.form['mainroad'] == 'yes' else 0,
        1 if request.form['guestroom'] == 'yes' else 0,
        1 if request.form['basement'] == 'yes' else 0,
        1 if request.form['hotwaterheating'] == 'yes' else 0,
        1 if request.form['airconditioning'] == 'yes' else 0,
        int(request.form['parking']),
        1 if request.form['prefarea'] == 'yes' else 0,
        {'furnished': 2, 'semi-furnished': 1, 'unfurnished': 0}[request.form['furnishingstatus']]
    ]
    prediction = model.predict([features])[0]
    return render_template('index.html', prediction=f"₹{int(prediction):,}")

if __name__ == '__main__':
    app.run(debug=True)
