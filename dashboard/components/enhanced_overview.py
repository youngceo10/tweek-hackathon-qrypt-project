import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def render_enhanced_overview():
    """Enhanced overview dashboard with executive summary"""
    
    st.header("📊 GhanaPay Elite - Executive Dashboard")
    st.markdown("**🇬🇭 Real-time Payment Analytics & Security Monitoring**")
    
    # Executive summary metrics
    st.subheader("💼 Executive Summary")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            "Daily Revenue",
            "GHS 45.2M",
            "12.3% ↗️",
            help="Total payment volume processed today"
        )
    
    with col2:
        st.metric(
            "System Uptime",
            "99.94%",
            "0.02% ↗️",
            help="Overall system availability"
        )
    
    with col3:
        st.metric(
            "Fraud Blocked",
            "GHS 2.4M",
            "15.7% ↗️",
            help="Amount of fraudulent transactions blocked"
        )
    
    with col4:
        st.metric(
            "Customer Satisfaction",
            "97.8%",
            "2.1% ↗️",
            help="Customer satisfaction score"
        )
    
    with col5:
        st.metric(
            "Processing Speed",
            "127ms",
            "15ms ↓",
            help="Average transaction processing time"
        )
    
    # Key performance indicators
    st.subheader("🎯 Key Performance Indicators")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Transaction volume trend
        dates = [(datetime.now() - timedelta(days=x)).strftime('%m-%d') for x in range(30, 0, -1)]
        volumes = [40 + 10 * np.sin(2 * np.pi * x / 7) + np.random.normal(0, 2) for x in range(30)]
        volumes = [max(30, vol) for vol in volumes]  # Ensure positive
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=dates,
            y=volumes,
            mode='lines+markers',
            name='Daily Volume (GHS M)',
            line=dict(color='#006B3F', width=3),
            fill='tonexty'
        ))
        
        fig.update_layout(
            title="📈 30-Day Transaction Volume Trend",
            xaxis_title="Date",
            yaxis_title="Volume (GHS Millions)",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Security metrics
        security_metrics = {
            'Fraud Detection Rate': 99.94,
            'False Positive Rate': 0.08,
            'System Security Score': 98.7,
            'Quantum Encryption Coverage': 100.0,
            'Compliance Score': 99.2
        }
        
        fig = go.Figure(go.Bar(
            x=list(security_metrics.values()),
            y=list(security_metrics.keys()),
            orientation='h',
            marker_color=['#CE1126', '#FCD116', '#006B3F', '#4ECDC4', '#FF6B6B']
        ))
        
        fig.update_layout(
            title="🛡️ Security Performance Metrics",
            xaxis_title="Score (%)",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Regional performance
    st.subheader("🌍 Regional Performance Overview")
    
    # Ghana regions performance data
    regions_data = {
        'Region': ['Greater Accra', 'Ashanti', 'Western', 'Eastern', 'Northern', 'Central', 'Volta', 'Upper East'],
        'Volume (GHS M)': [18.2, 12.7, 6.3, 8.1, 3.2, 4.8, 3.9, 2.1],
        'Growth Rate (%)': [15.3, 12.8, 8.9, 11.2, 18.7, 9.4, 13.1, 16.8],
        'Fraud Rate (%)': [0.12, 0.08, 0.15, 0.06, 0.04, 0.09, 0.07, 0.03],
        'Customer Count': [125000, 98000, 45000, 67000, 28000, 38000, 32000, 18000]
    }
    
    regions_df = pd.DataFrame(regions_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            regions_df,
            x='Region',
            y='Volume (GHS M)',
            color='Growth Rate (%)',
            title="💰 Payment Volume by Region",
            color_continuous_scale='RdYlGn'
        )
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(
            regions_df,
            x='Customer Count',
            y='Volume (GHS M)',
            size='Growth Rate (%)',
            color='Fraud Rate (%)',
            hover_name='Region',
            title="📊 Customer Base vs Volume Analysis",
            color_continuous_scale='RdYlBu_r'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Payment method breakdown
    st.subheader("💳 Payment Method Performance")
    
    payment_methods = {
        'Method': ['Mobile Money', 'Bank Transfer', 'Card Payment', 'Digital Wallet', 'International'],
        'Volume (%)': [45.2, 28.7, 15.3, 8.9, 1.9],
        'Growth (%)': [18.3, 12.1, 8.7, 25.4, 35.2],
        'Success Rate (%)': [99.8, 99.5, 98.9, 99.2, 97.8]
    }
    
    methods_df = pd.DataFrame(payment_methods)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fig = px.pie(
            methods_df,
            values='Volume (%)',
            names='Method',
            title="Volume Distribution",
            color_discrete_sequence=['#CE1126', '#FCD116', '#006B3F', '#4ECDC4', '#FF6B6B']
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.bar(
            methods_df,
            x='Method',
            y='Growth (%)',
            title="Growth Rate by Method",
            color='Growth (%)',
            color_continuous_scale='Greens'
        )
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        fig = px.bar(
            methods_df,
            x='Method',
            y='Success Rate (%)',
            title="Success Rate by Method",
            color='Success Rate (%)',
            color_continuous_scale='Blues'
        )
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    # System health overview
    st.subheader("🏥 System Health Overview")
    
    health_col1, health_col2, health_col3, health_col4 = st.columns(4)
    
    with health_col1:
        st.metric("API Uptime", "99.98%", "0.01%")
        st.metric("Database Health", "🟢 Excellent", "")
    
    with health_col2:
        st.metric("Queue Depth", "23 items", "-5")
        st.metric("Cache Hit Rate", "94.7%", "1.2%")
    
    with health_col3:
        st.metric("Active Users", "45,267", "2,134")
        st.metric("Peak Concurrent", "8,923", "456")
    
    with health_col4:
        st.metric("Error Rate", "0.02%", "-0.01%")
        st.metric("Avg Response", "127ms", "-15ms")
    
    # Quick actions
    st.subheader("⚡ Quick Actions")
    
    action_col1, action_col2, action_col3, action_col4 = st.columns(4)
    
    with action_col1:
        if st.button("📊 Generate Report", use_container_width=True):
            st.success("✅ Executive report generated!")
    
    with action_col2:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.success("✅ Data refreshed!")
    
    with action_col3:
        if st.button("🚨 View Alerts", use_container_width=True):
            st.info(f"📢 {len(st.session_state.fraud_alerts)} active alerts")
    
    with action_col4:
        if st.button("⚙️ System Settings", use_container_width=True):
            st.info("🔧 Settings panel opened")

def render_ghana_insights():
    """Ghana-specific payment insights"""
    
    st.header("🇬🇭 Ghana Payment Ecosystem Insights")
    
    # Ghana-specific metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Mobile Money Penetration", "84.2%", "3.1%")
    with col2:
        st.metric("Financial Inclusion", "76.8%", "5.4%")
    with col3:
        st.metric("Digital Payment Adoption", "68.9%", "12.3%")
    with col4:
        st.metric("Cross-Border Volume", "GHS 2.1M", "18.7%")
    
    # Mobile network performance
    st.subheader("📱 Mobile Network Performance")
    
    networks = ['MTN', 'Vodafone', 'AirtelTigo']
    network_data = {
        'Network': networks,
        'Market Share (%)': [48.2, 32.1, 19.7],
        'Transaction Volume (GHS M)': [21.8, 14.5, 8.9],
        'Success Rate (%)': [99.7, 99.4, 99.1],
        'Avg Response Time (ms)': [145, 162, 189]
    }
    
    network_df = pd.DataFrame(network_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            network_df,
            x='Network',
            y='Transaction Volume (GHS M)',
            color='Market Share (%)',
            title="📊 Transaction Volume by Network",
            color_continuous_scale='RdYlGn'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(
            network_df,
            x='Success Rate (%)',
            y='Avg Response Time (ms)',
            size='Market Share (%)',
            color='Network',
            title="🎯 Network Performance Matrix"
        )
        st.plotly_chart(fig, use_container_width=True)
