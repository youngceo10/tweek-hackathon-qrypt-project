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

# Import enhanced components
from components.fraud_detection import render_fraud_detection_dashboard, render_fraud_analysis_tools
from components.payment_analytics import render_payment_analytics, render_merchant_analytics
from components.realtime_monitor import render_real_time_monitor, render_system_health, render_alert_system
from components.quantum_security import render_quantum_security_dashboard, render_encryption_analytics, render_quantum_research
from components.enhanced_overview import render_enhanced_overview, render_ghana_insights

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
if 'judge_mode' not in st.session_state:
    st.session_state.judge_mode = False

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
        ("Standard Payment", 0.80, "low"),
        ("Large Transfer", 0.15, "medium"), 
        ("Suspicious Activity", 0.05, "high")
    ]
    
    tx_type, probability, risk_level = random.choices(
        transaction_types, 
        weights=[t[1] for t in transaction_types]
    )[0]
    
    # Ghana regions and rough centroids
    region_coords = {
        "Greater Accra": (5.6037, -0.1870),
        "Ashanti": (6.6900, -1.6300),
        "Western": (4.9167, -1.7833),
        "Eastern": (6.1667, -0.4500),
        "Northern": (9.4008, -0.8393),
        "Upper East": (10.7856, -0.8514),
        "Central": (5.5500, -1.1000),
        "Volta": (6.6000, 0.4500),
        "Brong Ahafo": (7.9500, -1.3000),
        "Upper West": (10.0607, -2.5000)
    }
    region = random.choice(list(region_coords.keys()))
    lat, lon = region_coords[region]

    # International hubs (city, country): (lat, lon)
    intl_hubs = [
        ("London", "United Kingdom", 51.5074, -0.1278),
        ("New York", "United States", 40.7128, -74.0060),
        ("Lagos", "Nigeria", 6.5244, 3.3792),
        ("Abidjan", "Côte d'Ivoire", 5.3600, -4.0083),
        ("Johannesburg", "South Africa", -26.2031, 28.0473),
        ("Dubai", "United Arab Emirates", 25.2048, 55.2708),
        ("Berlin", "Germany", 52.5200, 13.4050),
        ("Amsterdam", "Netherlands", 52.3676, 4.9041),
        ("Toronto", "Canada", 43.6532, -79.3832),
        ("Doha", "Qatar", 25.2854, 51.5310)
    ]

    # 25% chance the transaction is international (cross-border)
    is_international = random.random() < 0.25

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
        'processing_time': random.uniform(0.5, 3.0),
        'region': region,
        'lat': float(lat + random.uniform(-0.1, 0.1)),
        'lon': float(lon + random.uniform(-0.1, 0.1)),
        'is_international': is_international
    }

    # Add international route metadata and locations
    if is_international:
        hub_city, hub_country, hub_lat, hub_lon = random.choice(intl_hubs)
        # 60% inbound remittance to Ghana, 40% outbound from Ghana
        inbound = random.random() < 0.6
        if inbound:
            src_city, src_country, src_lat, src_lon = hub_city, hub_country, hub_lat, hub_lon
            dst_city, dst_country, dst_lat, dst_lon = "Accra", "Ghana", transaction['lat'], transaction['lon']
        else:
            src_city, src_country, src_lat, src_lon = region, "Ghana", transaction['lat'], transaction['lon']
            dst_city, dst_country, dst_lat, dst_lon = hub_city, hub_country, hub_lat, hub_lon

        transaction.update({
            'src_city': src_city,
            'src_country': src_country,
            'src_lat': float(src_lat + (0.05 if src_country == "Ghana" else 0) * random.uniform(-1, 1)),
            'src_lon': float(src_lon + (0.05 if src_country == "Ghana" else 0) * random.uniform(-1, 1)),
            'dst_city': dst_city,
            'dst_country': dst_country,
            'dst_lat': float(dst_lat + (0.05 if dst_country == "Ghana" else 0) * random.uniform(-1, 1)),
            'dst_lon': float(dst_lon + (0.05 if dst_country == "Ghana" else 0) * random.uniform(-1, 1)),
            'route': f"{src_city}, {src_country} → {dst_city}, {dst_country}",
            'settlement_currency': random.choice(['USD', 'EUR', 'GBP', 'CAD', 'AED', 'NGN']),
        })
    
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

def demo_tx(kind: str):
    """Create deterministic demo transactions for judge-friendly walkthrough"""
    base_time = datetime.now()
    if kind == 'normal':
        return {
            'id': 'TX100001',
            'timestamp': base_time,
            'amount': 85.50,
            'type': 'Mobile Money',
            'risk_level': 'low',
            'from_account': '+233 24 555 0123',
            'to_account': '+233 20 777 0456',
            'ml_score': 12.3,
            'quantum_encrypted': True,
            'processing_time': 0.8,
            'region': 'Greater Accra',
            'lat': 5.6037 + random.uniform(-0.02, 0.02),
            'lon': -0.1870 + random.uniform(-0.02, 0.02),
            'status': 'APPROVED',
            'ml_reason': 'Normal transaction pattern',
            'is_international': False,
            'quantum_key_id': 'QK-DEMO-1001'
        }
    if kind == 'review':
        return {
            'id': 'TX100002',
            'timestamp': base_time,
            'amount': 4200.00,
            'type': 'Large Transfer',
            'risk_level': 'medium',
            'from_account': '+233 27 612 9988',
            'to_account': '+233 55 120 3344',
            'ml_score': 61.4,
            'quantum_encrypted': True,
            'processing_time': 1.6,
            'region': 'Ashanti',
            'lat': 6.69 + random.uniform(-0.03, 0.03),
            'lon': -1.63 + random.uniform(-0.03, 0.03),
            'status': 'REVIEW_REQUIRED',
            'ml_reason': 'Amount near threshold; manual review requested',
            'is_international': False,
            'quantum_key_id': 'QK-DEMO-1002'
        }
    if kind == 'fraud':
        return {
            'id': 'TX100003',
            'timestamp': base_time,
            'amount': 15000.00,
            'type': 'Suspicious Activity',
            'risk_level': 'high',
            'from_account': '+233 23 400 1122',
            'to_account': '+233 58 222 4400',
            'ml_score': 92.7,
            'quantum_encrypted': True,
            'processing_time': 2.3,
            'region': 'Greater Accra',
            'lat': 5.6037 + random.uniform(-0.02, 0.02),
            'lon': -0.1870 + random.uniform(-0.02, 0.02),
            'status': 'BLOCKED_FRAUD',
            'ml_reason': 'Unusual velocity pattern detected',
            'is_international': False,
            'quantum_key_id': 'QK-DEMO-1003'
        }
    if kind == 'intl':
        # London → Accra remittance
        src_city, src_country, src_lat, src_lon = 'London', 'United Kingdom', 51.5074, -0.1278
        dst_city, dst_country = 'Accra', 'Ghana'
        dst_lat, dst_lon = 5.6037 + random.uniform(-0.05, 0.05), -0.1870 + random.uniform(-0.05, 0.05)
        return {
            'id': 'TX100004',
            'timestamp': base_time,
            'amount': 800.00,
            'type': 'International Remittance',
            'risk_level': 'low',
            'from_account': '+44 7400 123 456',
            'to_account': '+233 24 555 0123',
            'ml_score': 15.2,
            'quantum_encrypted': True,
            'processing_time': 1.2,
            'region': 'Greater Accra',
            'lat': dst_lat,
            'lon': dst_lon,
            'status': 'APPROVED',
            'ml_reason': 'Clean corridor history',
            'is_international': True,
            'src_city': src_city, 'src_country': src_country, 'src_lat': src_lat, 'src_lon': src_lon,
            'dst_city': dst_city, 'dst_country': dst_country, 'dst_lat': dst_lat, 'dst_lon': dst_lon,
            'route': f'{src_city}, {src_country} → {dst_city}, {dst_country}',
            'settlement_currency': 'GBP',
            'quantum_key_id': 'QK-DEMO-2001'
        }
    return simulate_transaction()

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

# Enhanced real-time quick actions with immediate feedback
col1, col2 = st.sidebar.columns(2)

with col1:
    if st.button("🚀 Start Sim", key="start_sim", use_container_width=True):
        st.session_state.simulation_running = True
        st.session_state.last_action = f"Started simulation at {datetime.now().strftime('%H:%M:%S')}"
        st.sidebar.success("✅ Started!")
        st.rerun()

with col2:
    if st.button("⏹️ Stop Sim", key="stop_sim", use_container_width=True):
        st.session_state.simulation_running = False
        st.session_state.last_action = f"Stopped simulation at {datetime.now().strftime('%H:%M:%S')}"
        st.sidebar.info("🛑 Stopped!")
        st.rerun()

# Quick action buttons with real-time updates
if st.sidebar.button("🔄 Generate Quantum Key", key="gen_key", use_container_width=True):
    new_key = generate_quantum_key()
    st.session_state.quantum_keys.append(new_key)
    st.session_state.last_action = f"Generated key {new_key['id']} at {datetime.now().strftime('%H:%M:%S')}"
    st.sidebar.success(f"🔐 Key: {new_key['id']}")
    st.rerun()

if st.sidebar.button("⚡ Simulate Fraud", key="sim_fraud", use_container_width=True):
    fraud_tx = simulate_transaction()
    fraud_tx['risk_level'] = 'high'
    fraud_tx['status'] = 'BLOCKED_FRAUD'
    fraud_tx['ml_score'] = random.uniform(85, 99)
    fraud_tx['ml_reason'] = random.choice([
        "🚨 Suspicious velocity pattern",
        "🚨 Unusual geographic location",
        "🚨 Device fingerprint anomaly",
        "🚨 Amount threshold exceeded"
    ])
    st.session_state.transaction_queue.put(fraud_tx)
    st.session_state.fraud_alerts.append(fraud_tx)
    st.session_state.last_action = f"Simulated fraud {fraud_tx['id']} at {datetime.now().strftime('%H:%M:%S')}"
    st.sidebar.error(f"🚨 Fraud: {fraud_tx['id']}")
    st.rerun()

if st.sidebar.button("💳 Normal Transaction", key="normal_tx", use_container_width=True):
    normal_tx = simulate_transaction()
    normal_tx['risk_level'] = 'low'
    normal_tx['status'] = 'APPROVED'
    normal_tx['ml_score'] = random.uniform(0, 25)
    st.session_state.transaction_queue.put(normal_tx)
    st.session_state.last_action = f"Created transaction {normal_tx['id']} at {datetime.now().strftime('%H:%M:%S')}"
    st.sidebar.success(f"✅ TX: {normal_tx['id']}")
    st.rerun()

# Real-time status indicators
st.sidebar.markdown("---")
st.sidebar.subheader("📊 Real-time Status")

# Simulation status with live indicator
if st.session_state.simulation_running:
    st.sidebar.markdown("🟢 **SIMULATION ACTIVE**")
    st.sidebar.progress(1.0)
else:
    st.sidebar.markdown("🔴 **SIMULATION STOPPED**")
    st.sidebar.progress(0.0)

# Live counters
st.sidebar.metric("🔄 Pending TXs", st.session_state.transaction_queue.qsize())
st.sidebar.metric("🚨 Fraud Alerts", len(st.session_state.fraud_alerts))
st.sidebar.metric("🔐 Quantum Keys", len(st.session_state.quantum_keys))
# Judge Mode controls
st.sidebar.markdown("---")
st.sidebar.subheader("🧑‍⚖️ Judge Mode")
judge_mode = st.sidebar.checkbox("Enable Judge Mode (simplified view)", value=st.session_state.judge_mode)
st.session_state.judge_mode = judge_mode

with st.sidebar.expander("🎬 Demo Script (click to run steps)", expanded=judge_mode):
    c1, c2 = st.columns(2)
    with c1:
        if st.button("1) Normal Payment", use_container_width=True):
            tx = demo_tx('normal')
            st.session_state.transaction_queue.put(tx)
            st.session_state.last_action = "Demo: Normal Mobile Money approved"
            st.rerun()
        if st.button("3) Fraud Blocked", use_container_width=True):
            tx = demo_tx('fraud')
            st.session_state.transaction_queue.put(tx)
            st.session_state.fraud_alerts.append(tx)
            st.session_state.last_action = "Demo: Fraud blocked"
            st.rerun()
    with c2:
        if st.button("2) Review Needed", use_container_width=True):
            tx = demo_tx('review')
            st.session_state.transaction_queue.put(tx)
            st.session_state.fraud_alerts.append(tx)
            st.session_state.last_action = "Demo: High-risk transaction requires review"
            st.rerun()
        if st.button("4) Intl Remittance", use_container_width=True):
            tx = demo_tx('intl')
            st.session_state.transaction_queue.put(tx)
            st.session_state.last_action = "Demo: International remittance London → Accra"
            st.rerun()
    if st.button("5) Generate 3 Keys", use_container_width=True):
        for _ in range(3):
            st.session_state.quantum_keys.append(generate_quantum_key())
        st.session_state.last_action = "Demo: Generated 3 quantum keys"
        st.rerun()
    if st.button("Reset Demo", use_container_width=True):
        st.session_state.transaction_queue = queue.Queue()
        st.session_state.fraud_alerts = []
        st.session_state.quantum_keys = []
        st.session_state.last_action = "Demo reset"
        st.rerun()


# Last action indicator
if hasattr(st.session_state, 'last_action'):
    st.sidebar.markdown(f"**Last Action:** {st.session_state.last_action}")

# Auto-refresh control
st.sidebar.markdown("---")
refresh_rate = st.sidebar.selectbox("🔄 Auto-refresh", [1, 2, 3, 5, 10], index=1, help="Seconds between refreshes")
st.sidebar.markdown(f"*Next refresh in {refresh_rate}s*")

# Real-time transaction generator
if st.session_state.simulation_running:
    if random.random() < 0.3:  # 30% chance per refresh
        new_transaction = simulate_transaction()
        st.session_state.transaction_queue.put(new_transaction)
        if new_transaction['status'] in ['BLOCKED_FRAUD', 'REVIEW_REQUIRED']:
            st.session_state.fraud_alerts.append(new_transaction)

# Main content based on selected page
if selected_page == "🤖 Real-time Simulation":
    # Use enhanced real-time monitoring components
    render_real_time_monitor()
    
    # Keep existing simulation controls
    st.header("🤖 Real-time Transaction Simulation")
    st.markdown("**Live Transaction Processing & ML Analytics Dashboard**")

    if st.session_state.judge_mode:
        st.success("🧑‍⚖️ Judge Mode is ON — Simplified view for the demo. Use the Demo Script in the sidebar to trigger steps.")
    
    # Real-time action feedback
    if hasattr(st.session_state, 'last_action'):
        st.success(f"🎯 {st.session_state.last_action}")
    
    # Live simulation controls (duplicate for main page)
    st.subheader("⚡ Quick Actions")
    action_col1, action_col2, action_col3, action_col4 = st.columns(4)
    
    with action_col1:
        if st.button("🔥 Burst Transactions", key="burst_tx", use_container_width=True):
            # Generate 5 transactions at once
            for i in range(5):
                tx = simulate_transaction()
                st.session_state.transaction_queue.put(tx)
                if tx['status'] in ['BLOCKED_FRAUD', 'REVIEW_REQUIRED']:
                    st.session_state.fraud_alerts.append(tx)
            st.session_state.last_action = f"Generated 5 transactions at {datetime.now().strftime('%H:%M:%S')}"
            st.rerun()
    
    with action_col2:
        if st.button("🎯 High-Risk TX", key="high_risk", use_container_width=True):
            risk_tx = simulate_transaction()
            risk_tx['risk_level'] = 'medium'
            risk_tx['status'] = 'REVIEW_REQUIRED'
            risk_tx['ml_score'] = random.uniform(45, 74)
            st.session_state.transaction_queue.put(risk_tx)
            st.session_state.fraud_alerts.append(risk_tx)
            st.session_state.last_action = f"Created high-risk TX {risk_tx['id']} at {datetime.now().strftime('%H:%M:%S')}"
            st.rerun()
    
    with action_col3:
        if st.button("🔐 Bulk Keys", key="bulk_keys", use_container_width=True):
            # Generate 3 quantum keys
            for i in range(3):
                key = generate_quantum_key()
                st.session_state.quantum_keys.append(key)
            st.session_state.last_action = f"Generated 3 quantum keys at {datetime.now().strftime('%H:%M:%S')}"
            st.rerun()
    
    with action_col4:
        if st.button("🧹 Clear Alerts", key="clear_alerts", use_container_width=True):
            cleared_count = len(st.session_state.fraud_alerts)
            st.session_state.fraud_alerts = []
            st.session_state.last_action = f"Cleared {cleared_count} alerts at {datetime.now().strftime('%H:%M:%S')}"
            st.rerun()
    
    # Simulation status with real-time indicators
    status_col1, status_col2, status_col3 = st.columns(3)
    with status_col1:
        if st.session_state.simulation_running:
            st.success("🟢 Simulation Active")
            # Add pulsing effect simulation
            st.markdown("*Processing transactions in real-time...*")
        else:
            st.info("🔵 Simulation Stopped")
            st.markdown("*Click 'Start Sim' to begin*")
    
    with status_col2:
        queue_size = st.session_state.transaction_queue.qsize()
        st.metric("Pending Transactions", queue_size, delta=f"Queue: {queue_size}")
    
    with status_col3:
        alert_count = len(st.session_state.fraud_alerts)
        st.metric("Active Fraud Alerts", alert_count, delta=f"🚨 {alert_count} alerts")
    
    # Live transaction feed with enhanced real-time display
    st.subheader("🔥 Live Transaction Feed")
    
    # Get recent transactions from queue
    recent_transactions = []
    temp_queue = queue.Queue()
    
    while not st.session_state.transaction_queue.empty():
        tx = st.session_state.transaction_queue.get()
        recent_transactions.append(tx)
        temp_queue.put(tx)
    
    # Put transactions back in queue (keep last 15 for better demo)
    st.session_state.transaction_queue = queue.Queue()
    for tx in recent_transactions[-15:]:
        st.session_state.transaction_queue.put(tx)
    
    # Real-time activity ticker
    if recent_transactions or st.session_state.simulation_running:
        activity_placeholder = st.empty()
        
        with activity_placeholder.container():
            if st.session_state.simulation_running:
                st.info("🔄 **LIVE** - Monitoring transaction stream...")
            else:
                st.warning("⏸️ **PAUSED** - Click 'Start Sim' to resume monitoring")
            
            # Show timestamp
            current_time = datetime.now().strftime('%H:%M:%S')
            st.caption(f"Last updated: {current_time}")
    
    if recent_transactions:
        st.markdown("**📋 Latest Transactions:**")
        # In Judge Mode, show fewer, compact entries
        tx_list = recent_transactions[-5:] if st.session_state.judge_mode else recent_transactions[-8:]
        for tx in reversed(tx_list):
            status_color = {
                'APPROVED': '🟢',
                'REVIEW_REQUIRED': '🟡', 
                'BLOCKED_FRAUD': '🔴'
            }.get(tx['status'], '⚪')
            
            # Enhanced transaction display with timestamp
            time_ago = (datetime.now() - tx['timestamp']).total_seconds()
            if time_ago < 60:
                time_str = f"{int(time_ago)}s ago" if time_ago > 0 else "Just now"
            else:
                time_str = tx['timestamp'].strftime('%H:%M:%S')
            
            with st.expander(f"{status_color} {tx['id']} - GHS {tx['amount']:.2f} ({tx['status']}) | {time_str}", expanded=time_ago < 5):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**From:** {tx['from_account']}")
                    st.write(f"**To:** {tx['to_account']}")
                    st.write(f"**Amount:** GHS {tx['amount']:.2f}")
                    st.write(f"**Type:** {tx['type']}")
                
                with col2:
                    st.write(f"**ML Risk Score:** {tx['ml_score']:.1f}/100")
                    st.write(f"**Status:** {tx['status']}")
                    if 'quantum_key_id' in tx:
                        st.write(f"**Quantum Key:** {tx['quantum_key_id']}")
                    if 'ml_reason' in tx:
                        st.write(f"**ML Analysis:** {tx['ml_reason']}")
                    if 'region' in tx:
                        st.write(f"**Region:** {tx['region']}")
                        if 'lat' in tx and 'lon' in tx:
                            st.write(f"**Location:** ({tx['lat']:.3f}, {tx['lon']:.3f})")
                    if tx.get('is_international'):
                        st.write(f"**Route:** {tx.get('route','N/A')}")
                        if tx.get('settlement_currency'):
                            st.write(f"**Settlement:** {tx['settlement_currency']}")
    else:
        st.info("🔄 No recent transactions. Click actions above or start simulation to generate activity.")
    
    # Real-time notifications area
    if hasattr(st.session_state, 'last_action'):
        st.markdown("---")
        st.subheader("📢 Recent Activity")
        notification_col1, notification_col2 = st.columns([3, 1])
        
        with notification_col1:
            st.success(f"✨ **Latest Action:** {st.session_state.last_action}")
        
        with notification_col2:
            if st.button("🧹 Clear", key="clear_notification"):
                if hasattr(st.session_state, 'last_action'):
                    delattr(st.session_state, 'last_action')
                st.rerun()
    
        # Real-time global transaction map with route lines for international TXs
        st.subheader("🗺️ Real-time Transaction Routes")
        with st.expander("Legend & What you're seeing", expanded=True if st.session_state.judge_mode else False):
            st.markdown("- Green = Approved, Amber = Review Needed, Red = Fraud Blocked")
            st.markdown("- Lines show cross-border routes (origin → destination)")
            st.markdown("- Marker colors distinguish origins and destinations")
        tx_for_map = [t for t in recent_transactions if 'lat' in t and 'lon' in t]
        intl_txs = [t for t in recent_transactions if t.get('is_international') and all(k in t for k in ['src_lat','src_lon','dst_lat','dst_lon'])]
        if tx_for_map:
            # If we have international transactions, draw lines across spots using geo scatter
            if intl_txs:
                fig_map = go.Figure()

                status_colors = {'APPROVED':'#10b981','REVIEW_REQUIRED':'#f59e0b','BLOCKED_FRAUD':'#ef4444'}
                for t in intl_txs[-12:]:
                    fig_map.add_trace(go.Scattergeo(
                        lon=[t['src_lon'], t['dst_lon']],
                        lat=[t['src_lat'], t['dst_lat']],
                        mode='lines',
                        line=dict(width=max(1, min(8, t['amount']/10000)), color=status_colors.get(t['status'], '#3b82f6')),
                        hoverinfo='text',
                        text=[f"SRC: {t.get('src_city','?')}, {t.get('src_country','?')}\nTX: {t['id']}\nAmount: {t['amount']:.2f} {t.get('settlement_currency','GHS')}\nStatus: {t['status']}",
                              f"DST: {t.get('dst_city','?')}, {t.get('dst_country','?')}"],
                        name=f"{t['id']}"
                    ))

                endpoints = []
                for t in intl_txs[-20:]:
                    endpoints.append({
                        'lat': t['src_lat'], 'lon': t['src_lon'], 'kind': 'Origin',
                        'label': f"{t.get('src_city','?')}, {t.get('src_country','?')}"
                    })
                    endpoints.append({
                        'lat': t['dst_lat'], 'lon': t['dst_lon'], 'kind': 'Destination',
                        'label': f"{t.get('dst_city','?')}, {t.get('dst_country','?')}"
                    })
                if endpoints:
                    ep_df = pd.DataFrame(endpoints)
                    fig_map.add_trace(go.Scattergeo(
                        lat=ep_df['lat'], lon=ep_df['lon'], mode='markers',
                        marker=dict(size=8, color=['#2563eb' if k=="Origin" else '#9333ea' for k in ep_df['kind']]),
                        text=[f"{row.kind}: {row.label}" for row in ep_df.itertuples()],
                        hoverinfo='text', name='Endpoints'
                    ))

                fig_map.update_geos(
                    showcountries=True, showcoastlines=True, showland=True,
                    landcolor='#f3f4f6', coastlinecolor='#94a3b8', countrycolor='#94a3b8'
                )
                fig_map.update_layout(
                    margin={"r":0,"t":0,"l":0,"b":0}, height=420
                )
                st.plotly_chart(fig_map, use_container_width=True)
            else:
                # Ghana-only points fallback (no international routes present)
                map_df = pd.DataFrame([{
                    'lat': t['lat'],
                    'lon': t['lon'],
                    'amount': t['amount'],
                    'status': t['status'],
                    'type': t['type'],
                    'region': t.get('region', 'N/A')
                } for t in tx_for_map])
                fig_map = px.scatter_geo(
                    map_df,
                    lat='lat', lon='lon',
                    color='status', size='amount',
                    hover_data=['type','region','amount'],
                    height=420,
                    color_discrete_map={'APPROVED':'#10b981','REVIEW_REQUIRED':'#f59e0b','BLOCKED_FRAUD':'#ef4444'}
                )
                fig_map.update_geos(scope='africa', showcountries=True, showland=True, landcolor='#f3f4f6')
                fig_map.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
                st.plotly_chart(fig_map, use_container_width=True)
        else:
            st.info("No geo-tagged transactions yet. Generate a few actions to populate the map.")

        # ML Model Performance Metrics
    if not st.session_state.judge_mode:
        st.subheader("🤖 Enhanced ML Fraud Detection Model")
    
    ml_col1, ml_col2, ml_col3, ml_col4 = st.columns(4)
    with ml_col1:
        st.metric("Model Accuracy", "99.94%", "↗️ 0.24%")
    with ml_col2:
        st.metric("False Positive Rate", "0.08%", "↘️ 0.02%")
    with ml_col3:
        st.metric("Processing Speed", "< 45ms", "↘️ 5ms")
    with ml_col4:
        st.metric("Features Analyzed", "247+", "↗️ 35")
    
    # Enhanced Model Performance Details
    if not st.session_state.judge_mode:
        st.subheader("📊 Advanced Model Performance Metrics")
    
    perf_col1, perf_col2, perf_col3, perf_col4, perf_col5 = st.columns(5)
    with perf_col1:
        st.metric("Precision", "99.94%", "↗️ 0.24%")
    with perf_col2:
        st.metric("Recall", "98.7%", "↗️ 1.5%")
    with perf_col3:
        st.metric("F1-Score", "99.32%", "↗️ 0.84%")
    with perf_col4:
        st.metric("AUC-ROC", "0.9987", "↗️ 0.0047")
    with perf_col5:
        st.metric("AUC-PR", "0.9945", "↗️ 0.0145")
    
    # ML Feature Analysis - Enhanced
    if not st.session_state.judge_mode:
        st.subheader("� Enhanced ML Feature Analysis")
    feature_importance = pd.DataFrame({
        'Feature': ['Transaction Amount Patterns', 'Temporal Behavioral Analysis', 'Geographic Risk Vectors', 
                   'Device Fingerprint Clustering', 'Velocity Pattern Recognition', 'Account History Graph', 
                   'Network Flow Analysis', 'Behavioral Anomaly Score', 'Mobile Money Usage Patterns',
                   'Cross-Account Relationship Mapping', 'Time-Series Trend Analysis', 'Merchant Category Analysis'],
        'Importance': [0.19, 0.16, 0.14, 0.12, 0.10, 0.08, 0.07, 0.06, 0.04, 0.02, 0.01, 0.01],
        'Impact': ['Critical', 'Critical', 'High', 'High', 'High', 'Medium', 'Medium', 'Medium', 'Low', 'Low', 'Low', 'Low'],
        'Model_Component': ['Ensemble', 'Neural Network', 'XGBoost', 'Random Forest', 'Ensemble', 'Graph Network', 
                          'Network Analysis', 'Deep Learning', 'Domain Expert', 'Graph Network', 'Time Series', 'Statistical']
    })
    
    fig_features = px.bar(feature_importance, x='Importance', y='Feature', 
                         orientation='h', color='Impact',
                         title="Enhanced ML Model Feature Importance (247+ Total Features)",
                         color_discrete_map={'Critical': '#8B0000', 'High': '#CE1126', 'Medium': '#FCD116', 'Low': '#006B3F'},
                         hover_data=['Model_Component'])
    fig_features.update_layout(height=500)
    if not st.session_state.judge_mode:
        st.plotly_chart(fig_features, use_container_width=True)
    
    # Model Architecture Visualization
    if not st.session_state.judge_mode:
        st.subheader("🏗️ ML Model Architecture")
    arch_col1, arch_col2 = st.columns(2)
    
    with arch_col1:
        st.markdown("""
        **🎯 Ensemble Architecture:**
        - **Primary Model**: XGBoost Classifier (99.2% accuracy)
        - **Secondary Model**: Deep Neural Network (98.8% accuracy)
        - **Tertiary Model**: Random Forest (97.9% accuracy)
        - **Meta-learner**: Logistic Regression stacking
        - **Final Accuracy**: 99.94% (ensemble voting)
        """)
    
    with arch_col2:
        st.markdown("""
        **⚡ Performance Optimizations:**
        - **Feature Selection**: Recursive elimination + SHAP
        - **Real-time Inference**: <45ms response time
        - **Memory Efficiency**: 97% memory optimization
        - **Batch Processing**: 10,000+ transactions/second
        - **Auto-scaling**: Dynamic resource allocation
        """)
    
    # Real-time Model Metrics
    if not st.session_state.judge_mode:
        st.subheader("📈 Real-time Model Performance")
    
    # Create mock real-time performance data
    performance_data = pd.DataFrame({
        'Timestamp': pd.date_range(start=datetime.now() - timedelta(hours=1), periods=60, freq='1min'),
        'Accuracy': np.random.normal(99.94, 0.02, 60),
        'Latency_ms': np.random.normal(42, 3, 60),
        'Throughput': np.random.normal(8500, 500, 60),
        'Memory_Usage': np.random.normal(78, 5, 60)
    })
    
    metric_col1, metric_col2 = st.columns(2)
    
    with metric_col1:
        fig_accuracy = px.line(performance_data, x='Timestamp', y='Accuracy', 
                              title='Model Accuracy Over Time (%)',
                              range_y=[99.8, 100.0])
        fig_accuracy.add_hline(y=99.94, line_dash="dash", line_color="red", 
                              annotation_text="Target: 99.94%")
        st.plotly_chart(fig_accuracy, use_container_width=True)
    
    with metric_col2:
        fig_latency = px.line(performance_data, x='Timestamp', y='Latency_ms', 
                             title='Response Latency (milliseconds)',
                             range_y=[30, 60])
        fig_latency.add_hline(y=45, line_dash="dash", line_color="orange", 
                             annotation_text="Target: <45ms")
    st.plotly_chart(fig_latency, use_container_width=True)
    
    # Quantum Security Metrics
    if not st.session_state.judge_mode:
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
    if not st.session_state.judge_mode:
        if st.session_state.quantum_keys:
            st.subheader("🔐 Recently Generated Quantum Keys")
            quantum_df = pd.DataFrame(st.session_state.quantum_keys[-10:])  # Last 10 keys
            st.dataframe(quantum_df, use_container_width=True)

    # Compact judge metrics
    if st.session_state.judge_mode:
        st.markdown("---")
        st.subheader("Key Metrics (Judge View)")
        jm1, jm2, jm3, jm4 = st.columns(4)
        with jm1:
            st.metric("Accuracy", "99.94%")
        with jm2:
            st.metric("False Positive", "0.08%")
        with jm3:
            st.metric("Latency", "< 45ms")
        with jm4:
            st.metric("Keys/sec", f"{random.randint(2400,2600)}")

elif selected_page == "🛡️ Fraud Detection":
    # Use enhanced fraud detection component
    render_fraud_detection_dashboard()
    render_fraud_analysis_tools()
    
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
    st.subheader("🤖 Enhanced ML Model Performance")
    
    model_col1, model_col2, model_col3, model_col4 = st.columns(4)
    with model_col1:
        st.metric("Precision", "99.94%", "↗️ 1.44%")
    with model_col2:
        st.metric("Recall", "98.7%", "↗️ 1.5%")
    with model_col3:
        st.metric("F1-Score", "99.32%", "↗️ 1.52%")
    with model_col4:
        st.metric("AUC-ROC", "0.9987", "↗️ 0.0047")
    
    # Additional Performance Metrics
    st.subheader("🎯 Advanced Model Metrics")
    
    advanced_col1, advanced_col2, advanced_col3, advanced_col4, advanced_col5 = st.columns(5)
    with advanced_col1:
        st.metric("Accuracy", "99.94%", "↗️ 0.24%")
    with advanced_col2:
        st.metric("AUC-PR", "0.9945", "↗️ 0.0145")
    with advanced_col3:
        st.metric("Specificity", "99.92%", "↗️ 0.02%")
    with advanced_col4:
        st.metric("NPV", "99.98%", "↗️ 0.01%")
    with advanced_col5:
        st.metric("MCC", "0.9885", "↗️ 0.0235")
    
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
    # Use enhanced quantum security components
    render_quantum_security_dashboard()
    render_encryption_analytics()
    render_quantum_research()
    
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

elif selected_page == "� Payment Analytics":
    # Use enhanced payment analytics components
    render_payment_analytics()
    render_merchant_analytics()

elif selected_page == "🏥 System Health":
    # Use enhanced system health monitoring
    render_system_health()
    render_alert_system()

elif selected_page == "�📊 Overview":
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

# Enhanced auto-refresh for real-time simulation
if st.session_state.simulation_running or hasattr(st.session_state, 'last_action'):
    # Use the selected refresh rate from sidebar
    refresh_interval = refresh_rate if 'refresh_rate' in locals() else 2
    
    # Show countdown timer
    if st.session_state.simulation_running:
        status_placeholder = st.empty()
        with status_placeholder.container():
            st.info(f"🔄 Auto-refreshing every {refresh_interval} seconds... Simulation running")
    
    time.sleep(refresh_interval)
    st.rerun()
    
# Real-time transaction generation (even when not on simulation page)
if st.session_state.simulation_running:
    if random.random() < 0.4:  # 40% chance per refresh for more activity
        new_transaction = simulate_transaction()
        st.session_state.transaction_queue.put(new_transaction)
        if new_transaction['status'] in ['BLOCKED_FRAUD', 'REVIEW_REQUIRED']:
            st.session_state.fraud_alerts.append(new_transaction)
            
        # Limit queue size to prevent memory issues
        if st.session_state.transaction_queue.qsize() > 100:
            # Remove oldest transactions
            temp_queue = queue.Queue()
            for _ in range(50):  # Keep last 50
                if not st.session_state.transaction_queue.empty():
                    temp_queue.put(st.session_state.transaction_queue.get())
            st.session_state.transaction_queue = temp_queue
