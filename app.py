from flask import Flask, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

model = pickle.load(open('model/model.pkl', 'rb'))

@app.route('/')
def home():
    return "Financial Anomaly Detection API Running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)[0]

    # IsolationForest: -1 anomaly, 1 normal
    result = 1 if prediction == -1 else 0

    return jsonify({
        "anomaly_prediction": result  # 1 = Fraud Risk
    })

@app.route('/export_csv', methods=['GET'])
def export_csv():
    df = pd.read_csv('data/transactions.csv')
    model = pickle.load(open('model/model.pkl', 'rb'))

    preds = model.predict(df.drop('transaction_id', axis=1))
    df['anomaly'] = [1 if p == -1 else 0 for p in preds]

    df.to_csv('output/anomaly_export.csv', index=False)

    return "CSV exported for Power BI"

if __name__ == '__main__':
    app.run(debug=True)