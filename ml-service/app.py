#!/usr/bin/env python3
"""
ML Service for Fraud Detection
Provides REST API for fraud scoring and model training
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Initialize global model and scaler
model = None
scaler = None

def load_model():
    """Load pre-trained model or create a new one"""
    global model, scaler
    try:
        model = joblib.load('models/fraud_model.pkl')
        scaler = joblib.load('models/scaler.pkl')
        print("✅ Loaded existing fraud detection model")
    except FileNotFoundError:
        # Create a simple model for demo
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        scaler = StandardScaler()
        print("🔄 Created new fraud detection model")

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'OK',
        'service': 'ml-fraud-detection',
        'timestamp': datetime.utcnow().isoformat(),
        'model_loaded': model is not None
    })

@app.route('/predict', methods=['POST'])
def predict_fraud():
    """Predict fraud probability for a transaction"""
    try:
        data = request.get_json()
        
        # Extract features from transaction
        features = extract_features(data)
        
        # Predict fraud probability
        if model is not None and scaler is not None:
            scaled_features = scaler.transform([features])
            fraud_probability = model.predict_proba(scaled_features)[0][1]
        else:
            # Fallback: simple rule-based scoring
            fraud_probability = simple_fraud_score(data)
        
        # Determine risk level
        risk_level = 'high' if fraud_probability > 0.7 else 'medium' if fraud_probability > 0.3 else 'low'
        
        return jsonify({
            'fraud_probability': float(fraud_probability),
            'risk_level': risk_level,
            'timestamp': datetime.utcnow().isoformat(),
            'transaction_id': data.get('transaction_id', 'unknown')
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def extract_features(transaction_data):
    """Extract numerical features from transaction data"""
    # Mock feature extraction - in real system, this would be more sophisticated
    amount = float(transaction_data.get('amount', 0))
    hour = datetime.now().hour
    
    # Simple features for demo
    features = [
        amount,
        hour,
        len(transaction_data.get('recipient', '')),
        1 if transaction_data.get('method') == 'mobile_money' else 0,
        1 if amount > 1000 else 0  # Large amount flag
    ]
    
    return features

def simple_fraud_score(data):
    """Simple rule-based fraud scoring for demo"""
    score = 0.1  # Base score
    
    amount = float(data.get('amount', 0))
    method = data.get('method', '')
    
    # High amount increases risk
    if amount > 5000:
        score += 0.4
    elif amount > 1000:
        score += 0.2
    
    # Late night transactions are riskier
    hour = datetime.now().hour
    if hour < 6 or hour > 22:
        score += 0.3
    
    # Mobile money might be riskier (demo logic)
    if method == 'mobile_money':
        score += 0.1
    
    return min(score, 0.99)  # Cap at 99%

@app.route('/train', methods=['POST'])
def train_model():
    """Train the fraud detection model with new data"""
    try:
        # This would normally train on real data
        # For demo, we'll create synthetic training data
        
        # Generate synthetic training data
        np.random.seed(42)
        n_samples = 1000
        
        # Features: amount, hour, recipient_length, is_mobile_money, is_large_amount
        X = np.random.rand(n_samples, 5)
        X[:, 0] *= 10000  # amount
        X[:, 1] *= 24     # hour
        X[:, 2] *= 50     # recipient length
        X[:, 3] = np.random.choice([0, 1], n_samples)  # is_mobile_money
        X[:, 4] = np.random.choice([0, 1], n_samples)  # is_large_amount
        
        # Generate labels (fraud = 1, legitimate = 0)
        # Higher amounts and mobile money have higher fraud probability
        fraud_prob = 0.1 + 0.3 * X[:, 4] + 0.2 * X[:, 3]
        y = np.random.binomial(1, fraud_prob)
        
        # Train model
        global model, scaler
        scaler.fit(X)
        X_scaled = scaler.transform(X)
        model.fit(X_scaled, y)
        
        # Save model
        os.makedirs('models', exist_ok=True)
        joblib.dump(model, 'models/fraud_model.pkl')
        joblib.dump(scaler, 'models/scaler.pkl')
        
        return jsonify({
            'status': 'success',
            'message': 'Model trained successfully',
            'samples': n_samples,
            'timestamp': datetime.utcnow().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    load_model()
    app.run(host='0.0.0.0', port=3002, debug=True)
