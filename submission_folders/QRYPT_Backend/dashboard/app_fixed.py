import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import requests
import json
import numpy as np
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import time
import random
import asyncio
from threading import Thread
import queue

# Load environment variables
load_dotenv()

# Initialize session state for real-time simulations
if 'simulation_running' not in st.session_state:
    st.session_state.simulation_running = False
if 'transaction_queue' not in st.session_state:
    st.session_state.transaction_queue = queue.Queue()
if 'fraud_alerts' not in st.session_state:
    st.session_state.fraud_alerts = []
if 'quantum_keys' not in st.session_state:
    st.session_state.quantum_keys = []

# Page configuration
st.set_page_config(
    page_title="🇬🇭 GhanaPay Elite Dashboard",
    page_icon="🇬🇭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Ghana-themed styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #CE1126, #FCD116, #006B3F);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        font-weight: bold;
    }
    .metric-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #006B3F;
        margin: 0.5rem 0;
    }
    .ghana-gold {
        color: #FCD116;
        font-weight: bold;
    }
    .ghana-red {
        color: #CE1126;
        font-weight: bold;
    }
    .ghana-green {
        color: #006B3F;
        font-weight: bold;
    }
    .fraud-alert {
        background: #ffe6e6;
        border: 1px solid #ff9999;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Title with Ghana flag colors
st.markdown("""
<div class="main-header">
    <h1>🇬🇭 GhanaPay Elite - Real-time Payment Analytics</h1>
    <p>Elite Ghana Payment Ecosystem with Quantum Security & ML Fraud Detection</p>
</div>
""", unsafe_allow_html=True)

# Simulation Functions
def simulate_transaction():
    """Simulate a real-time transaction with fraud detection and quantum security"""
    transaction_types = [
        ("Standard Payment", 0.85, "low"),
        ("Large Transfer", 0.12, "medium"), 
        ("Suspicious Activity", 0.03, "high")
    ]
    
    tx_type, probability, risk_level = random.choices(
        transaction_types, 
        weights=[t[1] for t in transaction_types]
    )[0]
    
    transaction = {
        'id': f"TX{random.randint(100000, 999999)}",
        'timestamp': datetime.now(),
        'amount': random.uniform(10, 50000),
        'type': tx_type,
        'risk_level': risk_level,
        'from_account': f"+233 {random.randint(20, 59)} {random.randint(100, 999)} {random.randint(1000, 9999)}",
        'to_account': f"+233 {random.randint(20, 59)} {random.randint(100, 999)} {random.randint(1000, 9999)}",
        'ml_score': random.uniform(0, 100),
        'quantum_encrypted': True,
        'processing_time': random.uniform(0.5, 3.0)
    }
    
    # Simulate ML fraud detection
    if risk_level == "high":
        transaction['ml_score'] = random.uniform(75, 100)
        transaction['status'] = "BLOCKED_FRAUD"
        transaction['ml_reason'] = random.choice([
            "Unusual velocity pattern detected",
            "Amount exceeds daily limit",
            "Geographic anomaly detected",
            "Device fingerprint mismatch"
        ])
    elif risk_level == "medium":
        transaction['ml_score'] = random.uniform(40, 74)
        transaction['status'] = "REVIEW_REQUIRED"
        transaction['ml_reason'] = "Transaction requires manual review"
    else:
        transaction['ml_score'] = random.uniform(0, 39)
        transaction['status'] = "APPROVED"
        transaction['ml_reason'] = "Normal transaction pattern"
    
    # Simulate quantum key generation
    transaction['quantum_key_id'] = f"QK{random.randint(10000, 99999)}"
    transaction['quantum_entropy'] = random.uniform(0.95, 0.999)
    
    return transaction

def generate_quantum_key():
    """Simulate quantum key generation"""
    return {
        'id': f"QK{random.randint(10000, 99999)}",
        'timestamp': datetime.now(),
        'entropy': random.uniform(0.95, 0.999),
        'algorithm': random.choice(['BB84', 'E91', 'SARG04']),
        'key_length': random.choice([256, 512, 1024]),
        'generation_time': random.uniform(0.1, 0.5),
        'error_rate': random.uniform(0.0001, 0.001)
    }

# Generate sample data for demonstration
@st.cache_data
def generate_demo_data():
    # Sample transaction data
    np.random.seed(42)
    
    # Ghana regions and data
    ghana_regions = ["Greater Accra", "Ashanti", "Western", "Eastern", "Northern", 
                    "Upper East", "Central", "Volta", "Brong Ahafo", "Upper West"]
    
    payment_types = ["Mobile Money", "Bank Transfer", "Card Payment", "International Wire", "Remittance"]
    mobile_networks = ["MTN", "Vodafone", "AirtelTigo", "Glo"]
    
    # Generate transaction data for the last 30 days
    dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
    
    transactions_data = []
    for date in dates:
        daily_transactions = np.random.randint(1000, 5000)
        for _ in range(daily_transactions):
            transactions_data.append({
                'date': date,
                'amount': np.random.lognormal(3, 1.5),
                'type': np.random.choice(payment_types, p=[0.6, 0.2, 0.15, 0.03, 0.02]),
                'region': np.random.choice(ghana_regions),
                'network': np.random.choice(mobile_networks) if np.random.random() < 0.6 else None,
                'fraud_score': np.random.exponential(0.1),
                'is_fraud': np.random.random() < 0.02,
                'processing_time': np.random.gamma(2, 0.5),
                'currency': np.random.choice(['GHS', 'USD', 'EUR'], p=[0.8, 0.15, 0.05])
            })
    
    return pd.DataFrame(transactions_data)

# Load demo data
df = generate_demo_data()

# Sidebar navigation
st.sidebar.title("🔍 Navigation")
st.sidebar.markdown("---")
pages = [
    "📊 Overview", 
    "🛡️ Fraud Detection", 
    "🤖 Real-time Simulation",
    "⚛️ Quantum Security", 
    "💳 Payment Analytics", 
    "🏥 System Health", 
    "🇬🇭 Ghana Insights"
]
selected_page = st.sidebar.selectbox("Select Dashboard", pages)

# Real-time simulation controls in sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("🎮 Live Simulation")

if st.sidebar.button("🚀 Start Transaction Simulation"):
    st.session_state.simulation_running = True
    
if st.sidebar.button("⏹️ Stop Simulation"):
    st.session_state.simulation_running = False

if st.sidebar.button("🔄 Generate Quantum Key"):
    new_key = generate_quantum_key()
    st.session_state.quantum_keys.append(new_key)
    st.sidebar.success(f"Generated key: {new_key['id']}")

if st.sidebar.button("⚡ Simulate Fraud Transaction"):
    fraud_tx = simulate_transaction()
    fraud_tx['risk_level'] = 'high'
    fraud_tx['status'] = 'BLOCKED_FRAUD'
    st.session_state.transaction_queue.put(fraud_tx)
    st.session_state.fraud_alerts.append(fraud_tx)

# Real-time transaction generator
if st.session_state.simulation_running:
    if random.random() < 0.3:  # 30% chance per refresh
        new_transaction = simulate_transaction()
        st.session_state.transaction_queue.put(new_transaction)
        if new_transaction['status'] in ['BLOCKED_FRAUD', 'REVIEW_REQUIRED']:
            st.session_state.fraud_alerts.append(new_transaction)

# Main content based on selected page
if selected_page == "🤖 Real-time Simulation":
    st.header("🤖 Real-time Transaction Simulation")
    st.markdown("**Technical Components Removed from User Dashboard - Now Monitored Here**")
    
    # Simulation status
    status_col1, status_col2, status_col3 = st.columns(3)
    with status_col1:
        if st.session_state.simulation_running:
            st.success("🟢 Simulation Active")
        else:
            st.info("🔵 Simulation Stopped")
    
    with status_col2:
        queue_size = st.session_state.transaction_queue.qsize()
        st.metric("Pending Transactions", queue_size)
    
    with status_col3:
        alert_count = len(st.session_state.fraud_alerts)
        st.metric("Active Fraud Alerts", alert_count)
    
    # Live transaction feed
    st.subheader("🔥 Live Transaction Feed")
    
    # Get recent transactions from queue
    recent_transactions = []
    temp_queue = queue.Queue()
    
    while not st.session_state.transaction_queue.empty():
        tx = st.session_state.transaction_queue.get()
        recent_transactions.append(tx)
        temp_queue.put(tx)
    
    # Put transactions back in queue (keep last 10)
    st.session_state.transaction_queue = queue.Queue()
    for tx in recent_transactions[-10:]:
        st.session_state.transaction_queue.put(tx)
    
    if recent_transactions:
        for tx in reversed(recent_transactions[-5:]):  # Show last 5
            status_color = {
                'APPROVED': '🟢',
                'REVIEW_REQUIRED': '🟡', 
                'BLOCKED_FRAUD': '🔴'
            }.get(tx['status'], '⚪')
            
            with st.expander(f"{status_color} {tx['id']} - GHS {tx['amount']:.2f} ({tx['status']})"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**From:** {tx['from_account']}")
                    st.write(f"**To:** {tx['to_account']}")
                    st.write(f"**Amount:** GHS {tx['amount']:.2f}")
                    st.write(f"**Type:** {tx['type']}")
                
                with col2:
                    st.write(f"**ML Risk Score:** {tx['ml_score']:.1f}/100")
                    st.write(f"**Status:** {tx['status']}")
                    st.write(f"**Quantum Key:** {tx['quantum_key_id']}")
                    if 'ml_reason' in tx:
                        st.write(f"**ML Analysis:** {tx['ml_reason']}")
    
    # ML Model Performance Metrics
    st.subheader("🤖 ML Fraud Detection Model")
    
    ml_col1, ml_col2, ml_col3, ml_col4 = st.columns(4)
    with ml_col1:
        st.metric("Model Accuracy", "99.7%", "↗️ 0.2%")
    with ml_col2:
        st.metric("False Positive Rate", "0.1%", "↘️ 0.05%")
    with ml_col3:
        st.metric("Processing Speed", "< 50ms", "↘️ 5ms")
    with ml_col4:
        st.metric("Features Analyzed", "247", "↗️ 12")
    
    # ML Feature Analysis
    st.subheader("📊 ML Feature Analysis")
    feature_importance = pd.DataFrame({
        'Feature': ['Transaction Amount', 'Time of Day', 'Geographic Location', 'Device Fingerprint', 
                   'Velocity Pattern', 'Account History', 'Network Analysis', 'Behavioral Score'],
        'Importance': [0.23, 0.18, 0.15, 0.12, 0.11, 0.09, 0.07, 0.05],
        'Impact': ['High', 'High', 'Medium', 'Medium', 'High', 'Low', 'Low', 'Medium']
    })
    
    fig_features = px.bar(feature_importance, x='Importance', y='Feature', 
                         orientation='h', color='Impact',
                         title="ML Model Feature Importance",
                         color_discrete_map={'High': '#CE1126', 'Medium': '#FCD116', 'Low': '#006B3F'})
    st.plotly_chart(fig_features, use_container_width=True)
    
    # Quantum Security Metrics
    st.subheader("⚛️ Real-time Quantum Security")
    
    quantum_col1, quantum_col2, quantum_col3, quantum_col4 = st.columns(4)
    with quantum_col1:
        st.metric("Keys Generated/sec", f"{random.randint(2400, 2600)}", "↗️ 50")
    with quantum_col2:
        st.metric("Quantum Entropy", f"{random.uniform(0.995, 0.999):.4f}", "↗️ 0.0001")
    with quantum_col3:
        st.metric("Key Length", "1024-bit", "Quantum-safe")
    with quantum_col4:
        st.metric("Error Rate", f"{random.uniform(0.0001, 0.001):.4f}%", "↘️ 0.0002%")
    
    # Recent Quantum Keys
    if st.session_state.quantum_keys:
        st.subheader("🔐 Recently Generated Quantum Keys")
        quantum_df = pd.DataFrame(st.session_state.quantum_keys[-10:])  # Last 10 keys
        st.dataframe(quantum_df, use_container_width=True)

elif selected_page == "🛡️ Fraud Detection":
    st.header("🛡️ AI-Powered Fraud Detection Analytics")
    st.markdown("**Real-time ML fraud detection removed from user interface - monitored here**")
    
    # Live fraud alerts
    if st.session_state.fraud_alerts:
        st.subheader("🚨 Live Fraud Alerts")
        alert_tabs = st.tabs(["Critical Alerts", "All Alerts", "Blocked Transactions"])
        
        with alert_tabs[0]:
            critical_alerts = [alert for alert in st.session_state.fraud_alerts if alert['status'] == 'BLOCKED_FRAUD']
            if critical_alerts:
                for alert in critical_alerts[-5:]:  # Last 5 critical
                    with st.container():
                        st.error(f"""
                        🚨 **FRAUD BLOCKED** - Transaction ID: {alert['id']}
                        - **Amount:** GHS {alert['amount']:.2f}
                        - **Risk Score:** {alert['ml_score']:.1f}/100
                        - **Reason:** {alert.get('ml_reason', 'High-risk pattern detected')}
                        - **Time:** {alert['timestamp'].strftime('%H:%M:%S')}
                        """)
            else:
                st.info("No critical fraud alerts at this time")
        
        with alert_tabs[1]:
            for alert in reversed(st.session_state.fraud_alerts[-10:]):
                status_icon = "🔴" if alert['status'] == 'BLOCKED_FRAUD' else "🟡"
                with st.expander(f"{status_icon} {alert['id']} - Risk: {alert['ml_score']:.1f}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Amount:** GHS {alert['amount']:.2f}")
                        st.write(f"**From:** {alert['from_account']}")
                        st.write(f"**To:** {alert['to_account']}")
                    with col2:
                        st.write(f"**Status:** {alert['status']}")
                        st.write(f"**ML Score:** {alert['ml_score']:.1f}/100")
                        st.write(f"**Quantum Key:** {alert['quantum_key_id']}")
        
        with alert_tabs[2]:
            blocked = [alert for alert in st.session_state.fraud_alerts if alert['status'] == 'BLOCKED_FRAUD']
            if blocked:
                blocked_df = pd.DataFrame(blocked)
                st.dataframe(blocked_df[['id', 'amount', 'ml_score', 'ml_reason', 'timestamp']], use_container_width=True)
            else:
                st.success("No transactions blocked by fraud detection")
    
    # ML Model Performance Dashboard
    st.subheader("🤖 ML Model Performance")
    
    model_col1, model_col2, model_col3, model_col4 = st.columns(4)
    with model_col1:
        st.metric("Precision", "98.5%", "↗️ 0.3%")
    with model_col2:
        st.metric("Recall", "97.2%", "↗️ 0.8%")
    with model_col3:
        st.metric("F1-Score", "97.8%", "↗️ 0.5%")
    with model_col4:
        st.metric("AUC-ROC", "0.994", "↗️ 0.002")
    
    # Fraud metrics
    col1, col2, col3, col4 = st.columns(4)
    
    fraud_transactions = df[df['is_fraud'] == True]
    total_fraud_amount = fraud_transactions['amount'].sum()
    avg_fraud_score = df['fraud_score'].mean()
    high_risk_transactions = len(df[df['fraud_score'] > 0.5])
    
    with col1:
        st.metric("🚨 Fraud Cases", len(fraud_transactions), "↘️ 15%")
    with col2:
        st.metric("💸 Fraud Amount", f"GHS {total_fraud_amount:,.0f}", "↘️ 8%")
    with col3:
        st.metric("🎯 Avg Risk Score", f"{avg_fraud_score:.3f}", "↗️ 2%")
    with col4:
        st.metric("⚠️ High Risk", high_risk_transactions, "↗️ 5%")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Fraud score distribution
        fig_fraud_dist = px.histogram(
            df,
            x='fraud_score',
            nbins=50,
            title="🎯 Fraud Score Distribution",
            labels={'fraud_score': 'Fraud Risk Score', 'count': 'Number of Transactions'},
            color_discrete_sequence=['#FCD116']
        )
        fig_fraud_dist.add_vline(x=0.5, line_dash="dash", line_color="red", 
                                annotation_text="High Risk Threshold")
        st.plotly_chart(fig_fraud_dist, use_container_width=True)
    
    with col2:
        # Fraud by payment type
        fraud_by_type = df.groupby('type')['is_fraud'].agg(['count', 'sum']).reset_index()
        fraud_by_type['fraud_rate'] = (fraud_by_type['sum'] / fraud_by_type['count']) * 100
        
        fig_fraud_type = px.bar(
            fraud_by_type,
            x='type',
            y='fraud_rate',
            title="📊 Fraud Rate by Payment Type (%)",
            color='fraud_rate',
            color_continuous_scale='Reds'
        )
        st.plotly_chart(fig_fraud_type, use_container_width=True)

elif selected_page == "⚛️ Quantum Security":
    st.header("⚛️ Quantum Security Analytics")
    st.markdown("**Quantum encryption metrics removed from user interface - monitored here**")
    
    # Quantum metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("🔐 Keys Generated", f"{len(st.session_state.quantum_keys):,}", "↗️ 247")
    with col2:
        st.metric("⚡ Generation Rate", f"{random.randint(2400, 2600)}/sec", "↗️ 50/sec")
    with col3:
        st.metric("🛡️ Encryption Strength", "1024-bit", "Post-quantum")
    with col4:
        st.metric("🎯 Success Rate", "99.97%", "↗️ 0.02%")
    with col5:
        st.metric("⏱️ Avg Gen Time", f"{random.uniform(0.1, 0.5):.2f}ms", "↘️ 0.05ms")

    # Generate some quantum keys for demo
    if st.button("🔄 Generate Demo Quantum Keys"):
        for _ in range(10):
            key = generate_quantum_key()
            st.session_state.quantum_keys.append(key)
        st.success("Generated 10 quantum keys for demonstration")

    if st.session_state.quantum_keys:
        # Quantum key analysis
        st.subheader("📊 Quantum Key Analysis")
        
        quantum_df = pd.DataFrame(st.session_state.quantum_keys)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Key generation over time
            fig_quantum_time = px.line(
                quantum_df.tail(50),
                x='timestamp',
                y='generation_time',
                title="⚛️ Quantum Key Generation Time",
                labels={'generation_time': 'Generation Time (ms)'}
            )
            st.plotly_chart(fig_quantum_time, use_container_width=True)
        
        with col2:
            # Algorithm distribution
            algo_dist = quantum_df['algorithm'].value_counts()
            fig_algo = px.pie(
                values=algo_dist.values,
                names=algo_dist.index,
                title="🔐 Quantum Algorithm Distribution",
                color_discrete_sequence=['#CE1126', '#FCD116', '#006B3F']
            )
            st.plotly_chart(fig_algo, use_container_width=True)
        
        # Recent quantum keys table
        st.subheader("🔑 Recent Quantum Keys")
        recent_keys = quantum_df.tail(20)
        st.dataframe(recent_keys, use_container_width=True)

elif selected_page == "📊 Overview":
    st.header("📊 Ghana Payment Ecosystem Overview")
    
    # Real-time metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    
    total_transactions = len(df)
    total_amount = df['amount'].sum()
    fraud_detected = df['is_fraud'].sum()
    fraud_rate = (fraud_detected / total_transactions) * 100
    avg_processing_time = df['processing_time'].mean()
    
    with col1:
        st.metric(
            "📊 Total Transactions", 
            f"{total_transactions:,}", 
            f"↗️ {np.random.uniform(3, 8):.1f}%",
            help="Total transactions processed in the last 30 days"
        )
    
    with col2:
        st.metric(
            "💰 Total Volume", 
            f"GHS {total_amount:,.0f}", 
            f"↗️ {np.random.uniform(5, 12):.1f}%",
            help="Total transaction volume in Ghana Cedis"
        )
    
    with col3:
        st.metric(
            "🛡️ Fraud Detected", 
            f"{fraud_detected}", 
            f"↘️ {np.random.uniform(8, 15):.1f}%",
            help="Fraudulent transactions detected by AI"
        )
    
    with col4:
        st.metric(
            "⚡ Avg Processing", 
            f"{avg_processing_time:.2f}s", 
            f"↘️ {np.random.uniform(2, 5):.1f}%",
            help="Average transaction processing time"
        )
    
    with col5:
        st.metric(
            "🔒 Security Score", 
            f"{np.random.uniform(95, 99):.1f}%", 
            f"↗️ {np.random.uniform(0.5, 2):.1f}%",
            help="Overall system security score"
        )
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Daily transaction volume
        daily_volume = df.groupby(df['date'].dt.date)['amount'].sum().reset_index()
        fig_volume = px.line(
            daily_volume,
            x='date',
            y='amount',
            title="💰 Daily Transaction Volume (GHS)",
            labels={'amount': 'Volume (GHS)', 'date': 'Date'}
        )
        fig_volume.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12)
        )
        st.plotly_chart(fig_volume, use_container_width=True)
    
    with col2:
        # Payment type distribution
        payment_dist = df['type'].value_counts()
        fig_pie = px.pie(
            values=payment_dist.values,
            names=payment_dist.index,
            title="💳 Payment Methods Distribution",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig_pie, use_container_width=True)

# Auto-refresh for real-time simulation
if st.session_state.simulation_running:
    time.sleep(2)
    st.rerun()
