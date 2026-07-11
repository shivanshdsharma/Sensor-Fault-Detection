from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
import joblib
import os

class ModelTrainer:
    def __init__(self):
        self.models = {
            'Logistic Regression': LogisticRegression(random_state=42),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
        }
        self.best_model = None
        self.best_model_name = None
        self.best_accuracy = 0

    def train_and_evaluate(self, X_train, X_test, y_train, y_test):
        results = {}
        for name, model in self.models.items():
            print(f"\n--- {name} ---")
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            report = classification_report(y_test, y_pred, target_names=['Normal', 'Fault'])
            cm = confusion_matrix(y_test, y_pred)
            print(f"Accuracy: {accuracy:.4f}")
            print(report)
            print(f"Confusion Matrix:\n{cm}")
            results[name] = {
                'model': model,
                'accuracy': accuracy,
                'predictions': y_pred,
                'report': report,
                'confusion_matrix': cm
            }
            if accuracy > self.best_accuracy:
                self.best_accuracy = accuracy
                self.best_model = model
                self.best_model_name = name
        print(f"\nBest Model: {self.best_model_name} (Accuracy: {self.best_accuracy:.4f})")
        return results

    def save_model(self, model, scaler, model_path='models/sensor_fault_model.pkl', scaler_path='models/scaler.pkl'):
        os.makedirs('models', exist_ok=True)
        joblib.dump(model, model_path)
        joblib.dump(scaler, scaler_path)
        print(f"Model saved to {model_path}")
        print(f"Scaler saved to {scaler_path}")