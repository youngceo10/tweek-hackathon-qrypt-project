import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def render_payment_analytics():
    """Enhanced payment analytics dashboard"""
    
    st.header("💳 Advanced Payment Analytics")
    
    # Payment volume metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Daily Volume",
            "GHS 45.2M",
            "12.3%",
            help="Total payment volume processed today"
        )
    
    with col2:
        st.metric(
            "Transaction Count",
            "156,847",
            "8.7%",
            help="Number of transactions processed today"
        )
    
    with col3:
        st.metric(
            "Success Rate",
            "99.91%",
            "0.02%",
            help="Percentage of successful transactions"
        )
    
    with col4:
        st.metric(
            "Avg Processing Time",
            "1.23s",
            "-0.15s",
            help="Average time to process a transaction"
        )
    
    # Payment method breakdown
    st.subheader("💰 Payment Method Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Payment method distribution
        methods = ['Mobile Money', 'Bank Transfer', 'Card Payment', 'Digital Wallet', 'International']
        volumes = [45.2, 28.7, 15.3, 8.9, 5.1]
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57']
        
        fig = px.pie(
            values=volumes,
            names=methods,
            title="Payment Volume by Method (GHS Millions)",
            color_discrete_sequence=colors
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Transaction count by method
        counts = [89456, 34567, 18903, 9876, 4045]
        
        fig = px.bar(
            x=methods,
            y=counts,
            title="Transaction Count by Method",
            color=methods,
            color_discrete_sequence=colors
        )
        fig.update_layout(showlegend=False, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    # Regional payment patterns
    st.subheader("🌍 Regional Payment Patterns")
    
    # Generate sample regional data
    regions = ['Greater Accra', 'Ashanti', 'Western', 'Eastern', 'Northern', 'Central', 'Volta', 'Upper East']
    daily_volumes = np.random.uniform(5, 25, len(regions))
    mobile_money_share = np.random.uniform(0.4, 0.8, len(regions))
    
    regional_df = pd.DataFrame({
        'Region': regions,
        'Daily Volume (GHS M)': daily_volumes,
        'Mobile Money Share': mobile_money_share,
        'Avg Transaction Size': np.random.uniform(150, 800, len(regions))
    })
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            regional_df,
            x='Region',
            y='Daily Volume (GHS M)',
            title="Daily Payment Volume by Region",
            color='Daily Volume (GHS M)',
            color_continuous_scale='Blues'
        )
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(
            regional_df,
            x='Mobile Money Share',
            y='Avg Transaction Size',
            size='Daily Volume (GHS M)',
            hover_name='Region',
            title="Mobile Money Adoption vs Transaction Size",
            color='Daily Volume (GHS M)',
            color_continuous_scale='Viridis'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Time-based analysis
    st.subheader("⏰ Transaction Timing Analysis")
    
    # Generate hourly transaction data
    hours = list(range(24))
    transaction_counts = [
        100 + 50 * np.sin(2 * np.pi * (h - 6) / 24) + np.random.normal(0, 10)
        for h in hours
    ]
    
    # Ensure positive values
    transaction_counts = [max(50, count) for count in transaction_counts]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=hours,
        y=transaction_counts,
        mode='lines+markers',
        name='Transaction Count',
        line=dict(color='#667eea', width=3),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title="Hourly Transaction Pattern",
        xaxis_title="Hour of Day",
        yaxis_title="Transaction Count",
        height=400
    )
    
    # Add peak hours annotation
    peak_hour = hours[np.argmax(transaction_counts)]
    fig.add_annotation(
        x=peak_hour,
        y=max(transaction_counts),
        text=f"Peak: {peak_hour:02d}:00",
        showarrow=True,
        arrowhead=2,
        arrowcolor="red"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Payment failure analysis
    st.subheader("🚫 Payment Failure Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Failure reasons
        failure_reasons = [
            'Insufficient Funds',
            'Network Timeout',
            'Invalid Account',
            'Fraud Detection',
            'Technical Error'
        ]
        failure_counts = [156, 89, 67, 34, 23]
        
        fig = px.bar(
            x=failure_counts,
            y=failure_reasons,
            orientation='h',
            title="Payment Failure Reasons",
            color=failure_counts,
            color_continuous_scale='Reds'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Failure rate by hour
        failure_rates = [
            0.5 + 0.3 * np.sin(2 * np.pi * (h - 12) / 24) + np.random.normal(0, 0.1)
            for h in hours
        ]
        failure_rates = [max(0.1, min(1.5, rate)) for rate in failure_rates]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=hours,
            y=failure_rates,
            mode='lines+markers',
            name='Failure Rate (%)',
            line=dict(color='#FF6B6B', width=2),
            fill='tonexty'
        ))
        
        fig.update_layout(
            title="Hourly Failure Rate",
            xaxis_title="Hour of Day",
            yaxis_title="Failure Rate (%)",
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)

def render_merchant_analytics():
    """Merchant-specific analytics"""
    
    st.subheader("🏪 Merchant Analytics")
    
    # Top merchants
    merchants = [
        'MTN Mobile Money', 'Vodafone Cash', 'AirtelTigo Money',
        'Ecobank Ghana', 'GCB Bank', 'Standard Chartered',
        'Shoprite', 'Melcom Group', 'Palace Hypermarket'
    ]
    
    merchant_data = pd.DataFrame({
        'Merchant': merchants,
        'Volume (GHS M)': np.random.uniform(2, 15, len(merchants)),
        'Transactions': np.random.randint(5000, 50000, len(merchants)),
        'Success Rate': np.random.uniform(0.95, 0.999, len(merchants)),
        'Avg Amount': np.random.uniform(100, 500, len(merchants))
    })
    
    # Sort by volume
    merchant_data = merchant_data.sort_values('Volume (GHS M)', ascending=False)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            merchant_data.head(6),
            x='Volume (GHS M)',
            y='Merchant',
            orientation='h',
            title="Top Merchants by Volume",
            color='Volume (GHS M)',
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(
            merchant_data,
            x='Transactions',
            y='Success Rate',
            size='Volume (GHS M)',
            hover_name='Merchant',
            title="Merchant Performance Matrix",
            color='Success Rate',
            color_continuous_scale='RdYlGn'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Detailed merchant table
    st.subheader("📊 Merchant Performance Table")
    
    formatted_merchant_data = merchant_data.copy()
    formatted_merchant_data['Volume (GHS M)'] = formatted_merchant_data['Volume (GHS M)'].round(2)
    formatted_merchant_data['Success Rate'] = (formatted_merchant_data['Success Rate'] * 100).round(2)
    formatted_merchant_data['Avg Amount'] = formatted_merchant_data['Avg Amount'].round(0)
    
    st.dataframe(
        formatted_merchant_data,
        use_container_width=True,
        column_config={
            "Success Rate": st.column_config.ProgressColumn(
                "Success Rate (%)",
                min_value=95,
                max_value=100,
                format="%.2f%%"
            ),
            "Volume (GHS M)": st.column_config.NumberColumn(
                "Volume (GHS M)",
                format="%.2f M"
            )
        }
    )
