
import streamlit as st
import pandas as pd
import joblib

# Load our trained model
model = joblib.load("house_price_model.pkl")

# Application title
st.title("House Price Prediction App")

st.write(
    "Enter the information about an area "
    "to estimate its median house value."
)

# Input fields
medinc = st.number_input("Median Income", min_value=0.0, value=3.0)
houseage = st.number_input("House Age", min_value=0.0, value=20.0)
averooms = st.number_input("Average Rooms", min_value=0.0, value=5.0)
avebedrms = st.number_input("Average Bedrooms", min_value=0.0, value=1.0)
population = st.number_input("Population", min_value=0.0, value=1000.0)
aveoccup = st.number_input("Average Occupancy", min_value=0.0, value=3.0)
latitude = st.number_input("Latitude", value=36.0)
longitude = st.number_input("Longitude", value=-119.0)

# Prediction button
if st.button("Predict House Value"):

    input_data = pd.DataFrame([[
        medinc,
        houseage,
        averooms,
        avebedrms,
        population,
        aveoccup,
        latitude,
        longitude
    ]], columns=[
        "MedInc",
        "HouseAge",
        "AveRooms",
        "AveBedrms",
        "Population",
        "AveOccup",
        "Latitude",
        "Longitude"
    ])

    prediction = model.predict(input_data)[0]

    # Convert from units of $100,000 to dollars
    predicted_value = prediction * 100000

    st.success(
        f"Estimated median house value: ${predicted_value:,.2f}"
    )
