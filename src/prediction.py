import pandas as pd
import joblib
import os

class FaultPredictor:
    def __init__(self, model_path='models/sensor_fault_model.pkl', scaler_path='models/scaler.pkl'):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found: {model_path}")
        if not os.path.exists(scaler_path):
            raise FileNotFoundError(f"Scaler not found: {scaler_path}")
        self.model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)

    def predict(self, value, hour, day_of_week, month):
        input_data = pd.DataFrame({
            'Value': [value],
            'Hour': [hour],
            'DayOfWeek': [day_of_week],
            'Month': [month]
        })
        scaled_data = self.scaler.transform(input_data)
        prediction = self.model.predict(scaled_data)
        return 'FAULT' if prediction[0] == 1 else 'NORMAL'