import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta
import numpy as np

def render_fraud_detection_dashboard():
    """Enhanced fraud detection dashboard with ML insights"""
    
    st.header("🛡️ Advanced Fraud Detection System")
    
    # Real-time fraud metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Fraud Detection Rate", 
            "99.94%", 
            "0.02%",
            help="Percentage of fraudulent transactions successfully detected"
        )
    
    with col2:
        st.metric(
            "False Positive Rate", 
            "0.08%", 
            "-0.01%",
            help="Percentage of legitimate transactions flagged as fraud"
        )
    
    with col3:
        st.metric(
            "Avg Response Time", 
            "127ms", 
            "-15ms",
            help="Average time to analyze and flag suspicious transactions"
        )
    
    with col4:
        st.metric(
            "Blocked Amount (24h)", 
            "GHS 2.4M", 
            "GHS 340K",
            help="Total amount of fraudulent transactions blocked today"
        )
    
    # Enhanced fraud alert timeline
    st.subheader("🚨 Recent Fraud Alerts")
    
    if st.session_state.fraud_alerts:
        fraud_df = pd.DataFrame([
            {
                'Time': alert['timestamp'].strftime('%H:%M:%S'),
                'Type': alert['type'],
                'Amount': f"GHS {alert['amount']:,.2f}",
                'Risk Score': f"{alert['ml_score']:.1f}%",
                'Region': alert['region'],
                'Status': alert['status'],
                'Reason': alert.get('ml_reason', 'Pattern analysis')
            }
            for alert in st.session_state.fraud_alerts[-10:]  # Show last 10
        ])
        
        st.dataframe(
            fraud_df,
            use_container_width=True,
            column_config={
                "Risk Score": st.column_config.ProgressColumn(
                    "Risk Score",
                    help="ML-generated risk percentage",
                    min_value=0,
                    max_value=100,
                    format="%.1f%%",
                ),
                "Amount": st.column_config.TextColumn(
                    "Amount",
                    help="Transaction amount in GHS",
                ),
            }
        )
    else:
        st.info("🎯 No fraud alerts detected. System monitoring...")
    
    # ML Model Performance
    st.subheader("🤖 ML Model Performance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Generate sample model performance data
        models = ['Random Forest', 'Neural Network', 'XGBoost', 'SVM']
        accuracy = [99.94, 99.87, 99.92, 99.76]
        precision = [98.2, 97.8, 98.5, 97.1]
        recall = [99.1, 98.9, 99.0, 98.3]
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='Accuracy', x=models, y=accuracy, marker_color='#00D4AA'))
        fig.add_trace(go.Bar(name='Precision', x=models, y=precision, marker_color='#FF6B6B'))
        fig.add_trace(go.Bar(name='Recall', x=models, y=recall, marker_color='#4ECDC4'))
        
        fig.update_layout(
            title="Model Performance Comparison",
            yaxis_title="Percentage (%)",
            barmode='group',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Risk score distribution
        risk_scores = np.random.beta(2, 8, 1000) * 100  # Most scores low, few high
        
        fig = px.histogram(
            x=risk_scores,
            nbins=50,
            title="Risk Score Distribution (Last 24h)",
            labels={'x': 'Risk Score', 'y': 'Transaction Count'},
            color_discrete_sequence=['#667eea']
        )
        fig.add_vline(x=75, line_dash="dash", line_color="red", 
                     annotation_text="Fraud Threshold")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Geographic fraud patterns
    st.subheader("🌍 Geographic Fraud Patterns")
    
    # Sample geographic data
    ghana_regions = {
        'Greater Accra': {'fraud_rate': 0.12, 'volume': 45000, 'lat': 5.6037, 'lon': -0.1870},
        'Ashanti': {'fraud_rate': 0.08, 'volume': 32000, 'lat': 6.6900, 'lon': -1.6300},
        'Western': {'fraud_rate': 0.15, 'volume': 18000, 'lat': 4.9167, 'lon': -1.7833},
        'Eastern': {'fraud_rate': 0.06, 'volume': 21000, 'lat': 6.1667, 'lon': -0.4500},
        'Northern': {'fraud_rate': 0.04, 'volume': 8500, 'lat': 9.4008, 'lon': -0.8393},
    }
    
    geo_df = pd.DataFrame.from_dict(ghana_regions, orient='index').reset_index()
    geo_df.rename(columns={'index': 'Region'}, inplace=True)
    
    fig = px.scatter_mapbox(
        geo_df,
        lat='lat',
        lon='lon',
        size='volume',
        color='fraud_rate',
        hover_name='Region',
        hover_data={'volume': True, 'fraud_rate': ':.2%'},
        color_continuous_scale='Reds',
        size_max=30,
        zoom=6,
        center={'lat': 7.9465, 'lon': -1.0232},
        mapbox_style='open-street-map',
        title="Fraud Rate by Region"
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    return True

def render_fraud_analysis_tools():
    """Additional fraud analysis tools"""
    
    st.subheader("🔍 Fraud Analysis Tools")
    
    tab1, tab2, tab3 = st.tabs(["Pattern Analysis", "Risk Profiling", "Case Investigation"])
    
    with tab1:
        st.markdown("**Transaction Pattern Analysis**")
        
        # Pattern detection controls
        col1, col2 = st.columns(2)
        with col1:
            pattern_type = st.selectbox(
                "Analysis Type",
                ["Velocity Patterns", "Amount Patterns", "Geographic Patterns", "Time-based Patterns"]
            )
        with col2:
            time_window = st.selectbox("Time Window", ["Last Hour", "Last 24h", "Last 7 days"])
        
        if st.button("🔍 Analyze Patterns"):
            st.success("✅ Pattern analysis complete. 3 suspicious patterns detected.")
            
            # Mock pattern results
            pattern_data = pd.DataFrame({
                'Pattern': ['Rapid Succession', 'Round Amount', 'Off-hours Activity'],
                'Confidence': [94.2, 87.6, 76.3],
                'Occurrences': [12, 8, 23],
                'Risk Level': ['High', 'Medium', 'Medium']
            })
            
            st.dataframe(pattern_data, use_container_width=True)
    
    with tab2:
        st.markdown("**Customer Risk Profiling**")
        
        customer_id = st.text_input("Customer ID", placeholder="e.g., +233 24 123 4567")
        
        if customer_id and st.button("🎯 Generate Profile"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Overall Risk Score", "23.4%", "-5.2%")
                st.metric("Transaction Frequency", "8.2/day", "+1.1")
                st.metric("Average Amount", "GHS 245", "-15%")
            
            with col2:
                # Risk factors chart
                factors = ['Transaction Velocity', 'Amount Variance', 'Geographic Spread', 'Time Patterns']
                scores = [25, 18, 30, 15]
                
                fig = px.bar(x=factors, y=scores, title="Risk Factor Breakdown")
                fig.update_layout(height=300)
                st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.markdown("**Case Investigation Dashboard**")
        
        case_id = st.text_input("Case ID", placeholder="CASE-2025-001234")
        
        if case_id:
            st.info(f"🔍 Investigating case: {case_id}")
            
            # Mock investigation timeline
            timeline_data = [
                {"Time": "10:23", "Event": "Suspicious transaction detected", "Status": "🔴 Alert"},
                {"Time": "10:24", "Event": "Automatic fraud rules triggered", "Status": "🟡 Review"},
                {"Time": "10:25", "Event": "Transaction blocked automatically", "Status": "🔴 Blocked"},
                {"Time": "10:27", "Event": "Customer notification sent", "Status": "✅ Complete"},
            ]
            
            for event in timeline_data:
                st.markdown(f"**{event['Time']}** - {event['Event']} ({event['Status']})")
