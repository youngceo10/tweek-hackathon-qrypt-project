# Real-time Fintech Dashboard
"""
Comprehensive Streamlit dashboard for monitoring:
- Real-time transaction processing
- Fraud detection analytics
- Quantum key generation
- ML model performance
- System metrics
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import json
import threading
from datetime import datetime, timedelta
import asyncio
import websockets
import requests
from typing import Dict, List

# Configure Streamlit page
st.set_page_config(
    page_title="QRYPT Fintech Dashboard",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .fraud-alert {
        background: linear-gradient(135deg, #ff6b6b 0%, #ff4757 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .success-card {
        background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .quantum-card {
        background: linear-gradient(135deg, #3742fa 0%, #2f3542 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

class DashboardData:
    """Centralized data management for dashboard"""
    
    def __init__(self):
        self.transaction_data = []
        self.fraud_alerts = []
        self.quantum_keys = []
        self.system_metrics = {}
        self.ml_performance = {}
        self.last_update = time.time()
        
        # Initialize with sample data
        self.initialize_sample_data()
    
    def initialize_sample_data(self):
        """Initialize with sample data for demonstration"""
        current_time = time.time()
        
        # Sample transactions
        for i in range(50):
            transaction = {
                'id': f'TXN{i+1:03d}',
                'timestamp': current_time - (i * 300),  # Every 5 minutes
                'amount': np.random.lognormal(5, 1),
                'status': np.random.choice(['completed', 'failed', 'blocked'], p=[0.85, 0.10, 0.05]),
                'risk_score': np.random.beta(2, 8),
                'location': np.random.choice(['Accra', 'Kumasi', 'Tamale', 'Cape Coast']),
                'platform': 'M-Pesa'
            }
            self.transaction_data.append(transaction)
        
        # Sample fraud alerts
        for i in range(10):
            alert = {
                'id': f'FRAUD{i+1:03d}',
                'timestamp': current_time - (i * 1800),  # Every 30 minutes
                'transaction_id': f'TXN{np.random.randint(1, 50):03d}',
                'risk_level': np.random.choice(['HIGH', 'MEDIUM'], p=[0.3, 0.7]),
                'reason': np.random.choice([
                    'High amount transaction',
                    'Unusual location',
                    'High frequency transactions',
                    'Device anomaly detected'
                ]),
                'amount': np.random.uniform(1000, 10000)
            }
            self.fraud_alerts.append(alert)
        
        # Sample quantum keys
        for i in range(20):
            key = {
                'id': f'QK{i+1:03d}',
                'timestamp': current_time - (i * 30),  # Every 30 seconds
                'entropy_bits': np.random.randint(256, 512),
                'key_length': 256,
                'generation_time_ms': np.random.uniform(10, 50)
            }
            self.quantum_keys.append(key)
        
        # System metrics
        self.system_metrics = {
            'transactions_per_second': np.random.uniform(50, 150),
            'fraud_detection_rate': np.random.uniform(2, 8),
            'average_processing_time': np.random.uniform(100, 300),
            'success_rate': np.random.uniform(92, 98),
            'active_users': np.random.randint(1000, 5000),
            'system_uptime': 99.8
        }
        
        # ML performance metrics
        self.ml_performance = {
            'precision': 0.92,
            'recall': 0.87,
            'f1_score': 0.89,
            'accuracy': 0.94,
            'false_positive_rate': 0.03
        }
    
    def get_recent_transactions(self, hours=24):
        """Get transactions from last N hours"""
        cutoff_time = time.time() - (hours * 3600)
        return [t for t in self.transaction_data if t['timestamp'] > cutoff_time]
    
    def get_recent_fraud_alerts(self, hours=24):
        """Get fraud alerts from last N hours"""
        cutoff_time = time.time() - (hours * 3600)
        return [a for a in self.fraud_alerts if a['timestamp'] > cutoff_time]

# Initialize dashboard data
@st.cache_resource
def get_dashboard_data():
    return DashboardData()

dashboard_data = get_dashboard_data()

def main():
    """Main dashboard interface"""
    
    # Header
    st.title("🔐 QRYPT Fintech Real-time Dashboard")
    st.markdown("**Quantum-secured financial transaction monitoring and fraud detection**")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Dashboard Controls")
        
        # Auto-refresh toggle
        auto_refresh = st.checkbox("Auto Refresh (30s)", value=True)
        
        # Time range selector
        time_range = st.selectbox(
            "Time Range",
            ["Last Hour", "Last 6 Hours", "Last 24 Hours", "Last 7 Days"],
            index=2
        )
        
        # Filters
        st.subheader("Filters")
        show_blocked = st.checkbox("Show Blocked Transactions", value=True)
        show_pending = st.checkbox("Show Pending Reviews", value=True)
        min_amount = st.number_input("Min Amount (GHS)", value=0, min_value=0)
        
        # Manual refresh button
        if st.button("🔄 Refresh Data"):
            st.rerun()
    
    # Auto-refresh logic
    if auto_refresh:
        time.sleep(0.1)  # Small delay to prevent excessive refreshing
        st.rerun()
    
    # Main content area
    col1, col2, col3, col4 = st.columns(4)
    
    # Key metrics cards
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>Transactions/sec</h3>
            <h2>{:.1f}</h2>
        </div>
        """.format(dashboard_data.system_metrics['transactions_per_second']), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="success-card">
            <h3>Success Rate</h3>
            <h2>{:.1f}%</h2>
        </div>
        """.format(dashboard_data.system_metrics['success_rate']), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="fraud-alert">
            <h3>Fraud Rate</h3>
            <h2>{:.1f}%</h2>
        </div>
        """.format(dashboard_data.system_metrics['fraud_detection_rate']), unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="quantum-card">
            <h3>Active Users</h3>
            <h2>{:,}</h2>
        </div>
        """.format(dashboard_data.system_metrics['active_users']), unsafe_allow_html=True)
    
    # Main dashboard sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Live Transactions", 
        "🚨 Fraud Detection", 
        "🔐 Quantum Security", 
        "🤖 ML Performance", 
        "📈 Analytics"
    ])
    
    with tab1:
        show_live_transactions()
    
    with tab2:
        show_fraud_detection()
    
    with tab3:
        show_quantum_security()
    
    with tab4:
        show_ml_performance()
    
    with tab5:
        show_analytics()

def show_live_transactions():
    """Display live transaction monitoring"""
    st.header("📊 Live Transaction Stream")
    
    # Real-time transaction chart
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Transaction Volume (Last 24 Hours)")
        
        # Generate time series data
        recent_transactions = dashboard_data.get_recent_transactions(24)
        
        # Create hourly buckets
        df = pd.DataFrame(recent_transactions)
        if not df.empty:
            df['datetime'] = pd.to_datetime(df['timestamp'], unit='s')
            df['hour'] = df['datetime'].dt.floor('H')
            
            hourly_counts = df.groupby(['hour', 'status']).size().reset_index(name='count')
            
            fig = px.bar(
                hourly_counts, 
                x='hour', 
                y='count', 
                color='status',
                color_discrete_map={
                    'completed': '#2ecc71',
                    'failed': '#e74c3c',
                    'blocked': '#f39c12'
                },
                title="Transactions by Hour and Status"
            )
            
            fig.update_layout(
                xaxis_title="Time",
                yaxis_title="Transaction Count",
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Recent Transactions")
        
        # Show recent transactions table
        recent_transactions = dashboard_data.get_recent_transactions(1)  # Last hour
        if recent_transactions:
            df = pd.DataFrame(recent_transactions[-10:])  # Last 10 transactions
            df['time'] = pd.to_datetime(df['timestamp'], unit='s').dt.strftime('%H:%M:%S')
            
            # Format for display
            display_df = df[['id', 'time', 'amount', 'status', 'location']].copy()
            display_df['amount'] = display_df['amount'].apply(lambda x: f"₵{x:.2f}")
            
            st.dataframe(
                display_df,
                column_config={
                    "id": "Transaction ID",
                    "time": "Time",
                    "amount": "Amount",
                    "status": "Status",
                    "location": "Location"
                },
                hide_index=True,
                use_container_width=True
            )
    
    # Transaction map
    st.subheader("🗺️ Transaction Geographic Distribution")
    
    # Create sample geographic data
    locations = {
        'Accra': {'lat': 5.6037, 'lon': -0.1870, 'transactions': 45},
        'Kumasi': {'lat': 6.6885, 'lon': -1.6244, 'transactions': 32},
        'Tamale': {'lat': 9.4008, 'lon': -0.8393, 'transactions': 18},
        'Cape Coast': {'lat': 5.1316, 'lon': -1.2464, 'transactions': 25}
    }
    
    # Create map
    map_data = []
    for city, data in locations.items():
        map_data.append({
            'city': city,
            'lat': data['lat'],
            'lon': data['lon'],
            'transactions': data['transactions']
        })
    
    map_df = pd.DataFrame(map_data)
    
    fig = px.scatter_mapbox(
        map_df,
        lat='lat',
        lon='lon',
        size='transactions',
        hover_name='city',
        hover_data={'transactions': True},
        zoom=6,
        height=400,
        title="Transaction Distribution Across Ghana"
    )
    
    fig.update_layout(
        mapbox_style="open-street-map",
        mapbox_center={"lat": 7.5, "lon": -1.0}
    )
    
    st.plotly_chart(fig, use_container_width=True)

def show_fraud_detection():
    """Display fraud detection monitoring"""
    st.header("🚨 Fraud Detection & Security")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Recent Fraud Alerts")
        
        recent_alerts = dashboard_data.get_recent_fraud_alerts(24)
        
        if recent_alerts:
            for alert in recent_alerts[-5:]:  # Show last 5 alerts
                risk_color = "#e74c3c" if alert['risk_level'] == 'HIGH' else "#f39c12"
                st.markdown(f"""
                <div style="background: {risk_color}; padding: 1rem; border-radius: 5px; margin: 0.5rem 0; color: white;">
                    <strong>🚨 {alert['risk_level']} RISK</strong><br>
                    Transaction: {alert['transaction_id']}<br>
                    Amount: ₵{alert['amount']:,.2f}<br>
                    Reason: {alert['reason']}<br>
                    Time: {datetime.fromtimestamp(alert['timestamp']).strftime('%H:%M:%S')}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No recent fraud alerts")
    
    with col2:
        st.subheader("Fraud Detection Trends")
        
        # Create fraud trend chart
        dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
        fraud_counts = np.random.poisson(5, 30)  # Sample data
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=dates,
            y=fraud_counts,
            mode='lines+markers',
            name='Fraud Attempts',
            line=dict(color='#e74c3c', width=3)
        ))
        
        fig.update_layout(
            title="Daily Fraud Detection Count (Last 30 Days)",
            xaxis_title="Date",
            yaxis_title="Fraud Attempts",
            height=300
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Risk score distribution
    st.subheader("📊 Risk Score Distribution")
    
    risk_scores = [t['risk_score'] for t in dashboard_data.transaction_data]
    
    fig = px.histogram(
        x=risk_scores,
        nbins=20,
        title="Transaction Risk Score Distribution",
        labels={'x': 'Risk Score', 'y': 'Number of Transactions'}
    )
    
    fig.add_vline(x=0.4, line_dash="dash", line_color="orange", 
                  annotation_text="Medium Risk Threshold")
    fig.add_vline(x=0.7, line_dash="dash", line_color="red", 
                  annotation_text="High Risk Threshold")
    
    st.plotly_chart(fig, use_container_width=True)

def show_quantum_security():
    """Display quantum security monitoring"""
    st.header("🔐 Quantum Security Dashboard")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="🔑 Keys Generated (24h)",
            value="2,847",
            delta="147"
        )
    
    with col2:
        st.metric(
            label="🔒 Encryption Strength",
            value="256-bit",
            delta="Post-Quantum"
        )
    
    with col3:
        st.metric(
            label="⚡ Generation Speed",
            value="25.3 ms",
            delta="-2.1 ms"
        )
    
    # Quantum key generation timeline
    st.subheader("🔑 Quantum Key Generation Timeline")
    
    # Create quantum key generation chart
    timestamps = [datetime.fromtimestamp(k['timestamp']) for k in dashboard_data.quantum_keys]
    generation_times = [k['generation_time_ms'] for k in dashboard_data.quantum_keys]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=timestamps,
        y=generation_times,
        mode='lines+markers',
        name='Generation Time',
        line=dict(color='#3742fa', width=2),
        marker=dict(size=6)
    ))
    
    fig.update_layout(
        title="Quantum Key Generation Performance",
        xaxis_title="Time",
        yaxis_title="Generation Time (ms)",
        height=300
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Entropy visualization
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎲 Entropy Sources")
        
        entropy_sources = {
            "Hardware RNG": 45,
            "System Noise": 25,
            "User Input": 15,
            "Network Timing": 15
        }
        
        fig = px.pie(
            values=list(entropy_sources.values()),
            names=list(entropy_sources.keys()),
            title="Entropy Source Distribution"
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📊 Key Statistics")
        
        # Display key statistics
        st.markdown("""
        <div class="quantum-card">
            <h4>📈 Generation Statistics</h4>
            <p><strong>Average Generation Time:</strong> 25.3 ms</p>
            <p><strong>Success Rate:</strong> 99.97%</p>
            <p><strong>Entropy Quality:</strong> High</p>
            <p><strong>Active Clients:</strong> 12</p>
        </div>
        """, unsafe_allow_html=True)

def show_ml_performance():
    """Display ML model performance metrics"""
    st.header("🤖 ML Model Performance Dashboard")
    
    # Model performance metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="🎯 Precision",
            value=f"{dashboard_data.ml_performance['precision']:.3f}",
            delta="0.005"
        )
    
    with col2:
        st.metric(
            label="📊 Recall",
            value=f"{dashboard_data.ml_performance['recall']:.3f}",
            delta="0.012"
        )
    
    with col3:
        st.metric(
            label="⚖️ F1-Score",
            value=f"{dashboard_data.ml_performance['f1_score']:.3f}",
            delta="0.008"
        )
    
    with col4:
        st.metric(
            label="✅ Accuracy",
            value=f"{dashboard_data.ml_performance['accuracy']:.3f}",
            delta="0.003"
        )
    
    # Model performance over time
    st.subheader("📈 Model Performance Trends")
    
    # Generate sample performance data over time
    dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
    precision_trend = 0.92 + np.random.normal(0, 0.01, 30).cumsum() * 0.001
    recall_trend = 0.87 + np.random.normal(0, 0.01, 30).cumsum() * 0.001
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=dates,
        y=precision_trend,
        mode='lines',
        name='Precision',
        line=dict(color='#2ecc71', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=dates,
        y=recall_trend,
        mode='lines',
        name='Recall',
        line=dict(color='#3498db', width=2)
    ))
    
    fig.update_layout(
        title="ML Model Performance Over Time",
        xaxis_title="Date",
        yaxis_title="Score",
        height=400,
        yaxis=dict(range=[0.8, 1.0])
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Feature importance
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔍 Feature Importance")
        
        features = [
            "Transaction Amount",
            "Time of Day",
            "Transaction Velocity",
            "Location Risk",
            "Amount Deviation",
            "Device Risk",
            "User Age"
        ]
        
        importance = [0.25, 0.18, 0.16, 0.14, 0.12, 0.10, 0.05]
        
        fig = px.bar(
            x=importance,
            y=features,
            orientation='h',
            title="Feature Importance in Fraud Detection"
        )
        
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📊 Confusion Matrix")
        
        # Sample confusion matrix
        confusion_matrix = np.array([[950, 30], [25, 95]])
        
        fig = px.imshow(
            confusion_matrix,
            labels=dict(x="Predicted", y="Actual", color="Count"),
            x=['Normal', 'Fraud'],
            y=['Normal', 'Fraud'],
            text_auto=True,
            title="Fraud Detection Confusion Matrix"
        )
        
        st.plotly_chart(fig, use_container_width=True)

def show_analytics():
    """Display comprehensive analytics"""
    st.header("📈 Comprehensive Analytics")
    
    # Transaction volume analytics
    st.subheader("💰 Transaction Volume Analysis")
    
    # Generate sample volume data
    hours = pd.date_range(end=datetime.now(), periods=24, freq='H')
    volumes = np.random.lognormal(8, 0.5, 24) * 1000  # Sample transaction volumes
    
    fig = px.area(
        x=hours,
        y=volumes,
        title="Transaction Volume (Last 24 Hours)",
        labels={'x': 'Time', 'y': 'Volume (GHS)'}
    )
    
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)
    
    # Platform comparison
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📱 Platform Performance")
        
        platforms = ['M-Pesa', 'MTN Money', 'AirtelTigo', 'Vodafone Cash']
        success_rates = [97.5, 96.8, 95.2, 94.9]
        
        fig = px.bar(
            x=platforms,
            y=success_rates,
            title="Success Rate by Platform",
            color=success_rates,
            color_continuous_scale='Greens'
        )
        
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("⏱️ Processing Time Distribution")
        
        processing_times = np.random.lognormal(5, 0.5, 1000)
        
        fig = px.histogram(
            x=processing_times,
            nbins=30,
            title="Transaction Processing Time Distribution",
            labels={'x': 'Processing Time (ms)', 'y': 'Count'}
        )
        
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    # System health
    st.subheader("🖥️ System Health Metrics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # CPU usage gauge
        cpu_usage = 68
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = cpu_usage,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "CPU Usage (%)"},
            gauge = {
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 50], 'color': "lightgray"},
                    {'range': [50, 80], 'color': "yellow"},
                    {'range': [80, 100], 'color': "red"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }
        ))
        
        fig.update_layout(height=200)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Memory usage gauge
        memory_usage = 45
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = memory_usage,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Memory Usage (%)"},
            gauge = {
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkgreen"},
                'steps': [
                    {'range': [0, 50], 'color': "lightgray"},
                    {'range': [50, 80], 'color': "yellow"},
                    {'range': [80, 100], 'color': "red"}
                ]
            }
        ))
        
        fig.update_layout(height=200)
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        # Network latency gauge
        network_latency = 23
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = network_latency,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Network Latency (ms)"},
            gauge = {
                'axis': {'range': [0, 100]},
                'bar': {'color': "darkorange"},
                'steps': [
                    {'range': [0, 20], 'color': "lightgray"},
                    {'range': [20, 50], 'color': "yellow"},
                    {'range': [50, 100], 'color': "red"}
                ]
            }
        ))
        
        fig.update_layout(height=200)
        st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
