
# import streamlit as st
# import pandas as pd
# import numpy as np
# import pickle
# import os

# # --------------------------------------------------
# # 1. Page Configuration
# # --------------------------------------------------

# st.set_page_config(
#     page_title="House Price Predictor",
#     page_icon="🏠",
#     layout="centered"
# )

# st.title("🏠 California House Price Predictor")
# st.write(
#     "Predict the median house value using a trained "
#     "Linear Regression model."
# )

# st.divider()

# # --------------------------------------------------
# # 2. Model and Scaler Paths
# # --------------------------------------------------

# model_dir = (
#     r"D:\Maincrafts Technology\Artificial Intelligence & "
#     r"Machine Learning - Task 1\model"
# )

# model_path = os.path.join(
#     model_dir,
#     "house_price_linear_regression.pkl"
# )

# scalers_path = os.path.join(
#     model_dir,
#     "house_price_scalers.pkl"
# )

# # --------------------------------------------------
# # 3. Feature Definitions
# # --------------------------------------------------

# feature_columns = [
#     "MedInc",
#     "HouseAge",
#     "AveRooms",
#     "AveBedrms",
#     "Population",
#     "AveOccup",
#     "Latitude",
#     "Longitude"
# ]

# minmax_features = [
#     "MedInc",
#     "AveRooms",
#     "AveBedrms",
#     "Population",
#     "AveOccup"
# ]

# quantile_features = [
#     "HouseAge",
#     "Latitude",
#     "Longitude"
# ]

# # --------------------------------------------------
# # 4. Load Trained Model and Scalers
# # --------------------------------------------------

# @st.cache_resource
# def load_model_and_scalers():

#     if not os.path.exists(model_path):
#         raise FileNotFoundError(
#             f"Model file not found: {model_path}"
#         )

#     if not os.path.exists(scalers_path):
#         raise FileNotFoundError(
#             f"Scaler file not found: {scalers_path}"
#         )

#     with open(model_path, "rb") as file:
#         loaded_model = pickle.load(file)

#     with open(scalers_path, "rb") as file:
#         loaded_scalers = pickle.load(file)

#     # Load only the scalers actually saved by the notebook
#     loaded_minmax_scaler = loaded_scalers["minmax_scaler"]
#     loaded_quantile_scaler = loaded_scalers["quantile_scaler"]

#     return (
#         loaded_model,
#         loaded_minmax_scaler,
#         loaded_quantile_scaler
#     )


# try:
#     model, minmax_scaler, quantile_scaler = (
#         load_model_and_scalers()
#     )

#     st.success("Model and scalers loaded successfully!")

# except Exception as e:
#     st.error(f"Error loading model or scalers: {e}")
#     st.stop()

# # --------------------------------------------------
# # 5. Preprocessing Function
# # --------------------------------------------------

# def preprocess_input(input_data):

#     input_data = input_data[feature_columns].copy()

#     # Apply MinMaxScaler
#     input_data[minmax_features] = (
#         minmax_scaler.transform(
#             input_data[minmax_features]
#         )
#     )

#     # Apply QuantileTransformer
#     input_data[quantile_features] = (
#         quantile_scaler.transform(
#             input_data[quantile_features]
#         )
#     )

#     return input_data

# # --------------------------------------------------
# # 6. User Input Interface
# # --------------------------------------------------

# st.subheader("Enter House Details")

# with st.form("house_prediction_form"):

#     col1, col2 = st.columns(2)

#     with col1:
#         med_inc = st.number_input(
#             "Median Income",
#             min_value=0.0,
#             value=3.5,
#             step=0.1,
#             help="Median income in units of $10,000."
#         )

#         house_age = st.number_input(
#             "House Age",
#             min_value=1.0,
#             value=25.0,
#             step=1.0
#         )

#         ave_rooms = st.number_input(
#             "Average Rooms",
#             min_value=0.1,
#             value=5.0,
#             step=0.1
#         )

#         ave_bedrms = st.number_input(
#             "Average Bedrooms",
#             min_value=0.1,
#             value=1.0,
#             step=0.1
#         )

#     with col2:
#         population = st.number_input(
#             "Population",
#             min_value=1.0,
#             value=1000.0,
#             step=10.0
#         )

#         ave_occup = st.number_input(
#             "Average Occupancy",
#             min_value=0.1,
#             value=3.0,
#             step=0.1
#         )

#         latitude = st.number_input(
#             "Latitude",
#             min_value=32.0,
#             max_value=42.0,
#             value=34.0,
#             step=0.1
#         )

#         longitude = st.number_input(
#             "Longitude",
#             min_value=-125.0,
#             max_value=-114.0,
#             value=-118.0,
#             step=0.1
#         )

#     submitted = st.form_submit_button(
#         "Predict House Price",
#         use_container_width=True
#     )

# # --------------------------------------------------
# # 7. Prediction
# # --------------------------------------------------

# if submitted:

#     input_data = pd.DataFrame(
#         [[
#             med_inc,
#             house_age,
#             ave_rooms,
#             ave_bedrms,
#             population,
#             ave_occup,
#             latitude,
#             longitude
#         ]],
#         columns=feature_columns
#     )

#     try:
#         # Preprocess user input
#         processed_input = preprocess_input(input_data)

#         # Predict house value
#         prediction = model.predict(processed_input)

#         predicted_value = float(prediction[0])

#         # California Housing target is in units of $100,000
#         predicted_price = predicted_value * 100000

#         st.divider()

#         st.subheader("Prediction Result")

#         st.success(
#             f"Estimated Median House Value: "
#             f"${predicted_price:,.2f}"
#         )

#         st.metric(
#             label="Predicted House Value",
#             value=f"${predicted_price:,.2f}"
#         )

#         st.caption(
#             "Prediction generated using the trained "
#             "Linear Regression model."
#         )

#         with st.expander("View Input Data"):
#             st.dataframe(input_data, use_container_width=True)

#         with st.expander("View Preprocessed Data"):
#             st.dataframe(
#                 processed_input,
#                 use_container_width=True
#             )

#     except Exception as e:
#         st.error(f"Prediction error: {e}")

# # --------------------------------------------------
# # 8. Footer
# # --------------------------------------------------

# st.divider()

# st.caption(
#     "Artificial Intelligence & Machine Learning – Task 1"
# )

# st.caption(
#     "California Housing Dataset | Linear Regression"
# )

# # ===========================================================================================================
# # Streamlit Command to run the app

# # streamlit run "D:\Maincrafts Technology\Artificial Intelligence & Machine Learning - Task 1\app\app.py"
# # ===========================================================================================================


import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# --------------------------------------------------
# 1. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 California House Price Predictor")
st.write(
    "Predict the median house value using a trained "
    "Linear Regression model."
)

st.divider()

# --------------------------------------------------
# 2. Model and Scaler Paths
# --------------------------------------------------

# Automatically identify the project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Model directory
model_dir = os.path.join(BASE_DIR, "model")

# Model and scaler file paths
model_path = os.path.join(
    model_dir,
    "house_price_linear_regression.pkl"
)

scalers_path = os.path.join(
    model_dir,
    "house_price_scalers.pkl"
)

# --------------------------------------------------
# 3. Feature Definitions
# --------------------------------------------------

feature_columns = [
    "MedInc",
    "HouseAge",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup",
    "Latitude",
    "Longitude"
]

minmax_features = [
    "MedInc",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup"
]

quantile_features = [
    "HouseAge",
    "Latitude",
    "Longitude"
]

# --------------------------------------------------
# 4. Load Trained Model and Scalers
# --------------------------------------------------

@st.cache_resource
def load_model_and_scalers():

    # Check model directory
    if not os.path.isdir(model_dir):
        raise FileNotFoundError(
            f"Model directory not found: {model_dir}"
        )

    # Check model file
    if not os.path.isfile(model_path):
        raise FileNotFoundError(
            f"Model file not found: {model_path}"
        )

    # Check scaler file
    if not os.path.isfile(scalers_path):
        raise FileNotFoundError(
            f"Scaler file not found: {scalers_path}"
        )

    # Load trained model
    with open(model_path, "rb") as file:
        loaded_model = pickle.load(file)

    # Load saved scalers
    with open(scalers_path, "rb") as file:
        loaded_scalers = pickle.load(file)

    # Load the actual fitted scalers
    loaded_minmax_scaler = loaded_scalers["minmax_scaler"]
    loaded_quantile_scaler = loaded_scalers["quantile_scaler"]

    return (
        loaded_model,
        loaded_minmax_scaler,
        loaded_quantile_scaler
    )


try:
    model, minmax_scaler, quantile_scaler = (
        load_model_and_scalers()
    )

    st.success("Model and scalers loaded successfully!")

except Exception as e:
    st.error(f"Error loading model or scalers: {e}")
    st.stop()

# --------------------------------------------------
# 5. Preprocessing Function
# --------------------------------------------------

def preprocess_input(input_data):

    input_data = input_data[feature_columns].copy()

    # Apply MinMaxScaler
    input_data[minmax_features] = (
        minmax_scaler.transform(
            input_data[minmax_features]
        )
    )

    # Apply QuantileTransformer
    input_data[quantile_features] = (
        quantile_scaler.transform(
            input_data[quantile_features]
        )
    )

    return input_data

# --------------------------------------------------
# 6. User Input Interface
# --------------------------------------------------

st.subheader("Enter House Details")

with st.form("house_prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        med_inc = st.number_input(
            "Median Income",
            min_value=0.0,
            value=3.5,
            step=0.1,
            help="Median income in units of $10,000."
        )

        house_age = st.number_input(
            "House Age",
            min_value=1.0,
            value=25.0,
            step=1.0
        )

        ave_rooms = st.number_input(
            "Average Rooms",
            min_value=0.1,
            value=5.0,
            step=0.1
        )

        ave_bedrms = st.number_input(
            "Average Bedrooms",
            min_value=0.1,
            value=1.0,
            step=0.1
        )

    with col2:
        population = st.number_input(
            "Population",
            min_value=1.0,
            value=1000.0,
            step=10.0
        )

        ave_occup = st.number_input(
            "Average Occupancy",
            min_value=0.1,
            value=3.0,
            step=0.1
        )

        latitude = st.number_input(
            "Latitude",
            min_value=32.0,
            max_value=42.0,
            value=34.0,
            step=0.1
        )

        longitude = st.number_input(
            "Longitude",
            min_value=-125.0,
            max_value=-114.0,
            value=-118.0,
            step=0.1
        )

    submitted = st.form_submit_button(
        "Predict House Price",
        use_container_width=True
    )

# --------------------------------------------------
# 7. Prediction
# --------------------------------------------------

if submitted:

    input_data = pd.DataFrame(
        [[
            med_inc,
            house_age,
            ave_rooms,
            ave_bedrms,
            population,
            ave_occup,
            latitude,
            longitude
        ]],
        columns=feature_columns
    )

    try:
        # Preprocess user input
        processed_input = preprocess_input(input_data)

        # Predict house value
        prediction = model.predict(processed_input)

        predicted_value = float(prediction[0])

        # California Housing target is in units of $100,000
        predicted_price = predicted_value * 100000

        st.divider()

        st.subheader("Prediction Result")

        st.success(
            f"Estimated Median House Value: "
            f"${predicted_price:,.2f}"
        )

        st.metric(
            label="Predicted House Value",
            value=f"${predicted_price:,.2f}"
        )

        st.caption(
            "Prediction generated using the trained "
            "Linear Regression model."
        )

        with st.expander("View Input Data"):
            st.dataframe(
                input_data,
                use_container_width=True
            )

        with st.expander("View Preprocessed Data"):
            st.dataframe(
                processed_input,
                use_container_width=True
            )

    except Exception as e:
        st.error(f"Prediction error: {e}")

# --------------------------------------------------
# 8. Footer
# --------------------------------------------------

st.divider()

st.caption(
    "Artificial Intelligence & Machine Learning – Task 1"
)

st.caption(
    "California Housing Dataset | Linear Regression"
)

# --------------------------------------------------
# Run locally:
# streamlit run app/app.py
# --------------------------------------------------
