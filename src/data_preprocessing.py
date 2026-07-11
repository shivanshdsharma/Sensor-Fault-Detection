import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

class DataPreprocessor:
    def __init__(self):
        self.scaler = StandardScaler()
        self.lower_bound = None
        self.upper_bound = None

    def preprocess(self, data):
        data['Timestamp'] = pd.to_datetime(data['Timestamp'])
        data['Hour'] = data['Timestamp'].dt.hour
        data['DayOfWeek'] = data['Timestamp'].dt.dayofweek
        data['Month'] = data['Timestamp'].dt.month
        data = data.sort_values('Timestamp').reset_index(drop=True)
        q1 = data['Value'].quantile(0.25)
        q3 = data['Value'].quantile(0.75)
        iqr = q3 - q1
        self.lower_bound = q1 - 1.5 * iqr
        self.upper_bound = q3 + 1.5 * iqr
        data['Fault'] = ((data['Value'] < self.lower_bound) | (data['Value'] > self.upper_bound)).astype(int)
        print(f"Preprocessing complete!")
        print(f"Lower Bound: {self.lower_bound:.2f}")
        print(f"Upper Bound: {self.upper_bound:.2f}")
        print(f"Faults detected: {data['Fault'].sum()} ({data['Fault'].mean()*100:.2f}%)")
        return data

    def get_features_and_target(self, data):
        X = data[['Value', 'Hour', 'DayOfWeek', 'Month']]
        y = data['Fault']
        return X, y

    def scale_features(self, X_train, X_test=None):
        X_train_scaled = self.scaler.fit_transform(X_train)
        if X_test is not None:
            X_test_scaled = self.scaler.transform(X_test)
            return X_train_scaled, X_test_scaled
        return X_train_scaled