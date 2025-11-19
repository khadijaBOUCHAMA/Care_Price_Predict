from flask import Flask, render_template, request
from flask_cors import CORS, cross_origin
import pickle
import pandas as pd
import numpy as np
import json

app = Flask(__name__)
cors = CORS(app)
model = pickle.load(open('LinearRegressionModel.pkl', 'rb'))
car = pd.read_csv('Cleaned_Care.csv')


@app.route('/', methods=['GET', 'POST'])
def index():
    companies = sorted(car['company'].unique())
    car_models = sorted(car['name'].unique())
    year = [int(y) for y in sorted(car['year'].unique(),
                                   reverse=True)]  # Convertir en int
    # Convertir en liste si c'est un numpy.ndarray
    fuel_type = car['fuel_type'].unique().tolist()

    companies.insert(0, 'Select Company')
    return render_template('index.html', companies_json=json.dumps(companies),
                           car_models_json=json.dumps(car_models),
                           years_json=json.dumps(year),  # Sérialiser en JSON
                           # Sérialiser en JSON
                           fuel_types_json=json.dumps(fuel_type))


@app.route('/predict', methods=['POST'])
@cross_origin()
def predict():
    company = request.form.get('company')
    car_model = request.form.get('car_models')
    year = request.form.get('year')
    fuel_type = request.form.get('fuel_type')
    driven = request.form.get('kilo_driven')

    prediction = model.predict(pd.DataFrame(columns=['name', 'company', 'year',
                                                     'kms_driven',
                                                     'fuel_type'],
                                            data=np.array([car_model, company,
                                                           year, driven,
                                                           fuel_type]).
                                            reshape(1, 5)))
    print(prediction)

    return str(np.round(prediction[0], 2))


if __name__ == '__main__':
    app.run()
