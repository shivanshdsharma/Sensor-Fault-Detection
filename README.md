# 🔧 Sensor Fault Detection System

A Machine Learning-based system that detects faults in industrial sensor readings using anomaly detection and classification techniques.

## 📋 Problem Statement

Industrial sensors generate continuous data streams. Detecting faults early can prevent equipment damage, reduce downtime, and save costs. This project builds an ML pipeline that automatically classifies sensor readings as **Normal** or **Fault**.

## 🛠️ Tech Stack

- **Python 3.10+**
- **Pandas & NumPy** — Data manipulation
- **Matplotlib & Seaborn** — Visualization
- **Scikit-learn** — Machine Learning (Isolation Forest, Random Forest, Logistic Regression)
- **Streamlit** — Web Application
- **Joblib** — Model serialization

## 📊 Dataset

- **62,629** sensor readings
- **3 columns:** Timestamp, SensorId, Value
- Values range from **6.89 to 149.60** (mean: 24.20)
- **~2.86%** of readings are anomalous (faults)

## 🔍 Approach

1. **Data Ingestion** — Load semicolon-delimited CSV data
2. **Preprocessing** — Parse timestamps, extract time features (Hour, DayOfWeek, Month)
3. **Anomaly Detection** — 3 methods compared:
   - IQR Method → 1,791 faults (2.86%)
   - Isolation Forest → 1,878 faults (3.00%)
   - Z-Score Method → 526 faults (0.84%)
4. **Classification** — Trained on IQR-labeled data:
   - Logistic Regression → 98.49% accuracy
   - **Random Forest → 100% accuracy** (Best Model)
5. **Deployment** — Streamlit web app for real-time predictions

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/sensor-fault-detection.git
cd sensor-fault-detection
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the model (run the notebook)
```bash
jupyter notebook notebooks/sensor_fault_detection.ipynb
```

### 4. Launch the web app
```bash
streamlit run app.py
```

## 📈 Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 98.49% | 1.00 | 0.48 | 0.65 |
| **Random Forest** | **100%** | **1.00** | **1.00** | **1.00** |

## 👤 Author

**Shivansh Sharma** — [GitHub]() | [LinkedIn](# 🔧 Sensor Fault Detection System

A Machine Learning-based system that detects faults in industrial sensor readings using anomaly detection and classification techniques.

## 📋 Problem Statement

Industrial sensors generate continuous data streams. Detecting faults early can prevent equipment damage, reduce downtime, and save costs. This project builds an ML pipeline that automatically classifies sensor readings as **Normal** or **Fault**.

## 🛠️ Tech Stack

- **Python 3.10+**
- **Pandas & NumPy** — Data manipulation
- **Matplotlib & Seaborn** — Visualization
- **Scikit-learn** — Machine Learning (Isolation Forest, Random Forest, Logistic Regression)
- **Streamlit** — Web Application
- **Joblib** — Model serialization

## 📊 Dataset

- **62,629** sensor readings
- **3 columns:** Timestamp, SensorId, Value
- Values range from **6.89 to 149.60** (mean: 24.20)
- **~2.86%** of readings are anomalous (faults)

## 🔍 Approach

1. **Data Ingestion** — Load semicolon-delimited CSV data
2. **Preprocessing** — Parse timestamps, extract time features (Hour, DayOfWeek, Month)
3. **Anomaly Detection** — 3 methods compared:
   - IQR Method → 1,791 faults (2.86%)
   - Isolation Forest → 1,878 faults (3.00%)
   - Z-Score Method → 526 faults (0.84%)
4. **Classification** — Trained on IQR-labeled data:
   - Logistic Regression → 98.49% accuracy
   - **Random Forest → 100% accuracy** (Best Model)
5. **Deployment** — Streamlit web app for real-time predictions

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/sensor-fault-detection.git
cd sensor-fault-detection
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the model (run the notebook)
```bash
jupyter notebook notebooks/sensor_fault_detection.ipynb
```

### 4. Launch the web app
```bash
streamlit run app.py
```

## 📈 Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 98.49% | 1.00 | 0.48 | 0.65 |
| **Random Forest** | **100%** | **1.00** | **1.00** | **1.00** |

## 👤 Author

**Shivansh Sharma** — [GitHub](https://github.com/shivanshdsharma)