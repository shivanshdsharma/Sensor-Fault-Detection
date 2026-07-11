import pandas as pd
import os

class DataIngestion:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self):
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File not found: {self.file_path}")
        data = pd.read_csv(self.file_path, sep=';')
        print(f"Data loaded successfully!")
        print(f"Shape: {data.shape}")
        print(f"Columns: {data.columns.tolist()}")
        return data