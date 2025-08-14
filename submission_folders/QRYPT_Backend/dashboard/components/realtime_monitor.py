import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import random

def render_real_time_monitor():
    """Enhanced real-time monitoring dashboard"""
    
    st.header("🚀 Real-Time Transaction Monitor")
    
    # Real-time status indicators
    col1, col2, col3, col4, col5 = st.columns(5)
    
    status_indicators = [
        ("System Status", "🟢 Operational", "success"),
        ("Queue Status", f"{random.randint(10, 50)} pending", "normal"),
        ("Load Average", f"{random.uniform(15, 85):.1f}%", "normal"),
        ("Response Time", f"{random.randint(80, 200)}ms", "normal"),
        ("Error Rate", f"{random.uniform(0.01, 0.1):.2f}%", "normal")
    ]
    
    for i, (label, value, status) in enumerate(status_indicators):
        with [col1, col2, col3, col4, col5][i]:
            if status == "success":
                st.success(f"**{label}**\n{value}")
            else:
                st.metric(label, value)
    
    # Live transaction feed
    st.subheader("📊 Live Transaction Feed")
    
    if st.session_state.simulation_running:
        st.success("🔴 Live Mode: Transactions streaming...")
    else:
        st.info("⏸️ Simulation paused. Click 'Start Sim' in sidebar to begin.")
    
    # Transaction feed container
    feed_container = st.container()
    
    # Get recent transactions from queue
    recent_transactions = []
    temp_queue = []
    
    # Extract transactions from queue for display
    while not st.session_state.transaction_queue.empty():
        tx = st.session_state.transaction_queue.get()
        recent_transactions.append(tx)
        temp_queue.append(tx)
    
    # Put transactions back in queue
    for tx in temp_queue:
        st.session_state.transaction_queue.put(tx)
    
    # Display recent transactions
    if recent_transactions:
        with feed_container:
            for tx in recent_transactions[-10:]:  # Show last 10
                status_color = {
                    'COMPLETED': '🟢',
                    'BLOCKED_FRAUD': '🔴',
                    'REVIEW_REQUIRED': '🟡',
                    'PROCESSING': '🔵'
                }.get(tx['status'], '⚪')
                
                risk_badge = ""
                if tx['ml_score'] > 75:
                    risk_badge = "🚨 HIGH RISK"
                elif tx['ml_score'] > 50:
                    risk_badge = "⚠️ MEDIUM RISK"
                else:
                    risk_badge = "✅ LOW RISK"
                
                st.markdown(
                    f"{status_color} **{tx['timestamp'].strftime('%H:%M:%S')}** | "
                    f"GHS {tx['amount']:,.2f} | {tx['type']} | "
                    f"{risk_badge} ({tx['ml_score']:.1f}%) | "
                    f"{tx['region']} | {tx['status']}"
                )
    else:
        st.info("No recent transactions. Start simulation to see live data.")
    
    # Real-time charts
    st.subheader("📈 Real-Time Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Transaction volume over time
        times = [(datetime.now() - timedelta(minutes=x)).strftime('%H:%M') for x in range(30, 0, -1)]
        volumes = [random.randint(80, 200) for _ in times]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=times,
            y=volumes,
            mode='lines+markers',
            name='Transactions/min',
            line=dict(color='#667eea', width=3),
            fill='tonexty'
        ))
        
        fig.update_layout(
            title="Transaction Volume (Last 30 min)",
            xaxis_title="Time",
            yaxis_title="Transactions/min",
            height=300,
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Risk score distribution (live)
        risk_scores = [tx['ml_score'] for tx in recent_transactions] if recent_transactions else [random.uniform(0, 100) for _ in range(20)]
        
        fig = px.histogram(
            x=risk_scores,
            nbins=20,
            title="Risk Score Distribution (Live)",
            color_discrete_sequence=['#FF6B6B']
        )
        fig.add_vline(x=75, line_dash="dash", line_color="red", 
                     annotation_text="Fraud Threshold")
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    # Geographic distribution
    st.subheader("🌍 Geographic Transaction Distribution")
    
    if recent_transactions:
        geo_data = pd.DataFrame([
            {
                'lat': tx['lat'],
                'lon': tx['lon'],
                'amount': tx['amount'],
                'risk_score': tx['ml_score'],
                'region': tx['region'],
                'status': tx['status']
            }
            for tx in recent_transactions[-20:]  # Last 20 transactions
        ])
        
        fig = px.scatter_mapbox(
            geo_data,
            lat='lat',
            lon='lon',
            size='amount',
            color='risk_score',
            hover_name='region',
            hover_data={'amount': ':,.2f', 'risk_score': ':.1f', 'status': True},
            color_continuous_scale='RdYlBu_r',
            size_max=20,
            zoom=6,
            center={'lat': 7.9465, 'lon': -1.0232},
            mapbox_style='open-street-map',
            title="Live Transaction Map"
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Start simulation to see geographic distribution of transactions.")

def render_system_health():
    """System health monitoring dashboard"""
    
    st.subheader("🏥 System Health Monitor")
    
    # System metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("CPU Usage", f"{random.uniform(20, 80):.1f}%", "2.1%")
        st.metric("Memory Usage", f"{random.uniform(40, 90):.1f}%", "-1.5%")
    
    with col2:
        st.metric("Network I/O", f"{random.uniform(100, 500):.0f} MB/s", "15 MB/s")
        st.metric("Disk Usage", f"{random.uniform(60, 85):.1f}%", "0.2%")
    
    with col3:
        st.metric("Active Connections", f"{random.randint(1000, 5000):,}", "127")
        st.metric("Queue Depth", f"{random.randint(5, 50)}", "-3")
    
    # Service status
    st.subheader("🔧 Service Status")
    
    services = [
        ("Payment Gateway", "🟢 Healthy", 99.99, "2.3s"),
        ("Fraud Detection ML", "🟢 Healthy", 99.94, "127ms"),
        ("Quantum Encryption", "🟢 Healthy", 99.98, "45ms"),
        ("Database Cluster", "🟢 Healthy", 99.97, "12ms"),
        ("Message Queue", "🟡 Warning", 98.45, "234ms"),
        ("External APIs", "🟢 Healthy", 99.12, "456ms")
    ]
    
    service_df = pd.DataFrame(services, columns=['Service', 'Status', 'Uptime %', 'Avg Response'])
    
    st.dataframe(
        service_df,
        use_container_width=True,
        column_config={
            "Uptime %": st.column_config.ProgressColumn(
                "Uptime %",
                min_value=95,
                max_value=100,
                format="%.2f%%"
            )
        }
    )
    
    # Performance trends
    st.subheader("📊 Performance Trends")
    
    # Generate sample performance data
    hours = list(range(24))
    cpu_usage = [30 + 20 * np.sin(2 * np.pi * (h - 12) / 24) + np.random.normal(0, 5) for h in hours]
    memory_usage = [50 + 15 * np.sin(2 * np.pi * (h - 8) / 24) + np.random.normal(0, 3) for h in hours]
    response_time = [100 + 50 * np.sin(2 * np.pi * (h - 18) / 24) + np.random.normal(0, 10) for h in hours]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=hours, y=cpu_usage, name='CPU Usage (%)',
        line=dict(color='#FF6B6B', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=hours, y=memory_usage, name='Memory Usage (%)',
        line=dict(color='#4ECDC4', width=2)
    ))
    
    # Secondary y-axis for response time
    fig.add_trace(go.Scatter(
        x=hours, y=response_time, name='Response Time (ms)',
        line=dict(color='#45B7D1', width=2),
        yaxis='y2'
    ))
    
    fig.update_layout(
        title="24-Hour Performance Trends",
        xaxis_title="Hour of Day",
        yaxis=dict(title="Usage (%)", side="left"),
        yaxis2=dict(title="Response Time (ms)", side="right", overlaying="y"),
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_alert_system():
    """Enhanced alert and notification system"""
    
    st.subheader("🚨 Alert Management System")
    
    # Alert summary
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Active Alerts", f"{len(st.session_state.fraud_alerts)}", "2")
    with col2:
        st.metric("Critical", "1", "0")
    with col3:
        st.metric("Warning", "3", "1")
    with col4:
        st.metric("Info", "5", "-2")
    
    # Alert configuration
    st.subheader("⚙️ Alert Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Fraud Detection Thresholds**")
        fraud_threshold = st.slider("Fraud Risk Threshold (%)", 0, 100, 75)
        velocity_limit = st.number_input("Velocity Alert (tx/min)", value=10)
        amount_threshold = st.number_input("Large Amount Alert (GHS)", value=10000)
    
    with col2:
        st.markdown("**System Alert Thresholds**")
        cpu_threshold = st.slider("CPU Alert Threshold (%)", 0, 100, 85)
        memory_threshold = st.slider("Memory Alert Threshold (%)", 0, 100, 90)
        response_threshold = st.number_input("Response Time Alert (ms)", value=1000)
    
    if st.button("💾 Save Alert Configuration"):
        st.success("✅ Alert configuration saved successfully!")
