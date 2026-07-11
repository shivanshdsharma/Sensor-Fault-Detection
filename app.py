import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="Sensor Fault Detection", page_icon="🔧", layout="wide")

st.title("🔧 Sensor Fault Detection System")
st.markdown("This app predicts whether a sensor reading indicates a **fault** or **normal** operation using Machine Learning.")

model_path = 'models/sensor_fault_model.pkl'
scaler_path = 'models/scaler.pkl'

if not os.path.exists(model_path) or not os.path.exists(scaler_path):
    st.error("Model files not found! Please train the model first by running the notebook.")
    st.stop()

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

st.sidebar.header("Input Sensor Reading")

value = st.sidebar.number_input("Sensor Value", min_value=0.0, max_value=200.0, value=24.5, step=0.1)
hour = st.sidebar.slider("Hour of Day", 0, 23, 12)
day_of_week = st.sidebar.selectbox("Day of Week", [
    (0, "Monday"), (1, "Tuesday"), (2, "Wednesday"),
    (3, "Thursday"), (4, "Friday"), (5, "Saturday"), (6, "Sunday")
], format_func=lambda x: x[1])
month = st.sidebar.slider("Month", 1, 12, 6)

if st.sidebar.button("🔍 Predict", use_container_width=True):
    input_data = pd.DataFrame({
        'Value': [value],
        'Hour': [hour],
        'DayOfWeek': [day_of_week[0]],
        'Month': [month]
    })
    scaled_data = scaler.transform(input_data)
    prediction = model.predict(scaled_data)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Input Values")
        st.write(f"**Sensor Value:** {value}")
        st.write(f"**Hour:** {hour}")
        st.write(f"**Day:** {day_of_week[1]}")
        st.write(f"**Month:** {month}")
    with col2:
        st.subheader("Prediction")
        if prediction[0] == 1:
            st.error("⚠️ FAULT DETECTED")
            st.write("The sensor reading is **abnormal**. Please check the sensor immediately.")
        else:
            st.success("✅ NORMAL")
            st.write("The sensor reading is **within normal range**. No action needed.")

st.markdown("---")
st.markdown("**How it works:** The model was trained on 62,629 sensor readings using Random Forest algorithm. "
            "It detects faults by identifying readings that fall outside the normal operating range.")