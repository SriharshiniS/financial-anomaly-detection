# Financial Transaction Anomaly Detection Dashboard

## 🚀 Features
- Detect fraudulent transactions using ML
- Unsupervised anomaly detection (Isolation Forest)
- Flask API
- Power BI integration (CSV export)
- Auto retraining system
- Docker support

## 🛠 Tech Stack
- Python
- Flask
- Scikit-learn
- Power BI

## ▶️ Run Project

### Train Model
python trainmodel.py

### Run API
python app.py

### Predict API (POST)
{
  "amount": 7000,
  "transaction_time": 2,
  "merchant_rating": 1,
  "location_risk": 5,
  "device_score": 0.2,
  "previous_fraud": 1
}

### Export CSV
http://127.0.0.1:5000/export_csv

## 🐳 Docker
docker build -t finance .
docker run -p 5000:5000 finance