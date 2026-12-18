
import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# -------------------------------
# Page configuration
# -------------------------------
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# -------------------------------
# Load trained model and scalers
# -------------------------------
model_dir = r"D:\Maincrafts Technology\Artificial Intelligence & Machine Learning - Task 1\model"

model_path = os.path.join(
    model_dir, "house_price_linear_regression.pkl"
)

scalers_path = os.path.join(
    model_dir, "house_price_scalers.pkl"
)

if not os.path.exists(model_path):
    st.error("Trained model file not found!")
    st.stop()

if not os.path.exists(scalers_path):
    st.error("Scaler file not found!")
    st.stop()

with open(model_path, "rb") as file:
    model = pickle.load(file)

with open(scalers_path, "rb") as file:
    scalers = pickle.load(file)

standard_scaler = scalers["standard_scaler"]
minmax_scaler = scalers["minmax_scaler"]

# -------------------------------
# Page title
# -------------------------------
st.title("🏠 California House Price Predictor")

st.write(
    "Enter housing details to predict the median house value."
)

# -------------------------------
# User input fields
# -------------------------------
st.subheader("Housing Details")

col1, col2 = st.columns(2)

with col1:

    MedInc = st.number_input(
        "Median Income",
        min_value=0.0,
        value=3.5
    )

    HouseAge = st.number_input(
        "House Age",
        min_value=0.0,
        max_value=100.0,
        value=20.0
    )

    AveRooms = st.number_input(
        "Average Rooms",
        min_value=0.1,
        value=5.0
    )

    AveBedrms = st.number_input(
        "Average Bedrooms",
        min_value=0.1,
        value=1.0
    )

with col2:

    Population = st.number_input(
        "Population",
        min_value=0.0,
        value=1000.0
    )

    AveOccup = st.number_input(
        "Average Occupancy",
        min_value=0.1,
        value=3.0
    )

    Latitude = st.number_input(
        "Latitude",
        min_value=32.0,
        max_value=42.0,
        value=36.0
    )

    Longitude = st.number_input(
        "Longitude",
        min_value=-125.0,
        max_value=-114.0,
        value=-119.0
    )

# -------------------------------
# Prediction
# -------------------------------
if st.button("Predict House Price", type="primary"):

    # Create input DataFrame in training feature order
    input_df = pd.DataFrame([{
        "MedInc": MedInc,
        "HouseAge": HouseAge,
        "AveRooms": AveRooms,
        "AveBedrms": AveBedrms,
        "Population": Population,
        "AveOccup": AveOccup,
        "Latitude": Latitude,
        "Longitude": Longitude
    }])

    # -------------------------------
    # Data preprocessing
    # -------------------------------

    # Apply log transformation
    input_df["MedInc"] = np.log1p(input_df["MedInc"])
    input_df["Population"] = np.log1p(input_df["Population"])

    # StandardScaler features
    standard_features = [
        "HouseAge", "Latitude", "Longitude"
    ]

    # MinMaxScaler features
    minmax_features = [
        "MedInc", "AveRooms", "AveBedrms",
        "Population", "AveOccup"
    ]

    # Apply fitted StandardScaler
    input_df[standard_features] = standard_scaler.transform(
        input_df[standard_features]
    )

    # Apply fitted MinMaxScaler
    input_df[minmax_features] = minmax_scaler.transform(
        input_df[minmax_features]
    )

    # -------------------------------
    # Generate prediction
    # -------------------------------
    prediction = model.predict(input_df)[0]

    # Convert target from $100,000 units to dollars
    predicted_dollars = prediction * 100000

    # -------------------------------
    # Display prediction
    # -------------------------------
    st.success("Prediction completed!")

    st.metric(
        label="Predicted Median House Value",
        value=f"${predicted_dollars:,.2f}"
    )

    st.caption(
        f"Model prediction: {prediction:.4f} "
        "in units of $100,000."
    )

# -------------------------------
# Run application
# -------------------------------
# python -m streamlit run app.py
