from flask import Flask,render_template,request
from flask_cors import CORS
import os
import pickle
import pandas as pd
import numpy as np
import os
import pickle
from sklearn.model_selection import train_test_split    

from sklearn.linear_model import LinearRegression

# Train and save the model if it doesn't exist
if not os.path.exists("LinearRegressionmodel.pkl"):
    model = LinearRegression()
    # Load dataset
    data_path = "Cleaned_Car_data.csv"
    if os.path.exists(data_path):
        car = pd.read_csv(data_path)
    else:
        raise FileNotFoundError("Dataset file 'Cleaned_Car_data.csv' not found!")

    # Features & Target
    X = car[['name', 'company', 'year', 'kms_driven', 'fuel_type']]
    y = car['Price']  # Change this if your target column is different

    # Convert categorical data to numbers
    X = pd.get_dummies(X, drop_first=True)

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train the model
    model.fit(X_train, y_train)
    with open("LinearRegressionmodel.pkl", 'wb') as file:
        pickle.dump(model, file)

# import os

# model_path = "/absolute/path/to/LinearRegressionmodel.pkl"  # Update the correct path
# if os.path.exists(model_path):
#     with open(model_path, 'rb') as file:
#         model = pickle.load(file)
# else:
#     print("Model file not found!")


app=Flask(__name__)
cors=CORS(app)

import os

# Ensure model file exists
model_path = "LinearRegressionmodel.pkl"
if os.path.exists(model_path):
    model = pickle.load(open(model_path, 'rb'))
else:
    raise FileNotFoundError("Model file 'LinearRegressionmodel.pkl' not found!")

# Ensure dataset file exists
data_path = "Cleaned_Car_data.csv"
if os.path.exists(data_path):
    car = pd.read_csv(data_path)
else:
    raise FileNotFoundError("Dataset file 'Cleaned_Car_data.csv' not found!")


# Features & Target
X = car[['name', 'company', 'year', 'kms_driven', 'fuel_type']]
y = car['Price']  # Change this if your target column is different

# Convert categorical data to numbers
X = pd.get_dummies(X, drop_first=True)

# Train-test split (used only for ensuring column consistency)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)



@app.route('/',methods=['GET','POST'])
def index():
    companies=sorted(car['company'].unique())
    car_models=sorted(car['name'].unique())
    year=sorted(car['year'].unique(),reverse=True)
    fuel_type=car['fuel_type'].unique()

    companies.insert(0,'Select Company')
    return render_template('index.html',companies=companies, car_models=car_models, years=year,fuel_types=fuel_type)


# @app.route('/predict',methods=['POST'])
# @cross_origin()
# def predict():

#     company=request.form.get('company')

#     car_model=request.form.get('car_models')
#     year=int(request.form.get('year'))
#     fuel_type=request.form.get('fuel_type')
#     kms_driven=int(request.form.get('kilo_driven'))

#     prediction=model.predict(pd.DataFrame(columns=['name', 'company', 'year', 'kms_driven', 'fuel_type'],
#                               data=np.array([car_model,company,year,kms_driven,fuel_type]).reshape(1, 5)))

#     print(request.form)
#     return str(np.round(prediction[0],2))

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get user input
        # Get user input
        company = request.form.get('company')
        car_model = request.form.get('car_models')
        year = int(request.form.get('year'))
        fuel_type = request.form.get('fuel_type')
        kms_driven = int(request.form.get('kilo_driven'))
        # Convert categorical data to match training model
        input_data = pd.get_dummies(input_data)
        # Convert categorical data to match training model
        input_data = pd.get_dummies(input_data)

        # Convert categorical data to match training model
        input_data = pd.get_dummies(input_data)

        # Ensure columns match training data
        missing_cols = set(X_train.columns) - set(input_data.columns)
        for col in missing_cols:
            input_data[col] = 0  # Add missing columns

        # Make sure column order is the same
        input_data = input_data[X_train.columns]

        # Predict
        prediction = model.predict(input_data)

        return str(np.round(prediction[0], 2))

    except Exception as e:
        return f"🚨 Error: {str(e)}"




if __name__=='__main__':
    app.run(debug=True)