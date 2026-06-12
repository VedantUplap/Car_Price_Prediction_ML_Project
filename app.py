import streamlit as st
import pandas as pd
import pickle


pipe = pickle.load(open('Model/LinearRegressionModel.pkl', 'rb'))


car = pd.read_csv('cleaned_dataset/cleaned_car_data.csv')

st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="",
    layout="centered"
)

st.title(" Car Price Prediction")
st.write("Enter car details to estimate the selling price.")


company = st.selectbox(
    "Select Company",
    sorted(car['company'].unique())
)

car_models = car[car['company'] == company]['name'].unique()

name = st.selectbox(
    "Select Car Model",
    sorted(car_models)
)

year = st.selectbox(
    "Manufacturing Year",
    sorted(car['year'].unique(), reverse=True)
)

fuel_type = st.selectbox(
    "Fuel Type",
    car['fuel_type'].unique()
)

kms_driven = st.number_input(
    "Kilometers Driven",
    min_value=0,
    step=1000
)


if st.button("Predict Price"):
    
    input_df = pd.DataFrame(
        [[name, company, year, kms_driven, fuel_type]],
        columns=['name', 'company', 'year', 'kms_driven', 'fuel_type']
    )

    prediction = pipe.predict(input_df)[0]

    st.success(
        f"Estimated Car Price: ₹ {int(prediction):,}"
    )