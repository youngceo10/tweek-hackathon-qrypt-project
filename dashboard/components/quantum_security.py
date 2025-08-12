import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def render_quantum_security_dashboard():
    """Enhanced quantum security monitoring"""
    
    st.header("⚛️ Quantum Security Control Center")
    
    # Quantum key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Active Quantum Keys",
            f"{len(st.session_state.quantum_keys)}",
            "+3",
            help="Number of quantum encryption keys currently active"
        )
    
    with col2:
        st.metric(
            "Key Generation Rate",
            "847/min",
            "23/min",
            help="Rate of new quantum key generation"
        )
    
    with col3:
        st.metric(
            "Encryption Strength",
            "4096-bit",
            "Quantum-resistant",
            help="Current encryption key strength"
        )
    
    with col4:
        st.metric(
            "Security Level",
            "99.999%",
            "0.001%",
            help="Overall quantum security assurance level"
        )
    
    # Quantum key status
    st.subheader("🔐 Quantum Key Management")
    
    if st.session_state.quantum_keys:
        key_data = []
        for key in st.session_state.quantum_keys[-20:]:  # Show last 20 keys
            key_data.append({
                'Key ID': key['id'],
                'Generated': key['generated'].strftime('%H:%M:%S'),
                'Strength': f"{key['strength']}-bit",
                'Status': key['status'],
                'Usage': f"{key['usage_count']}/1000",
                'Expires': key['expires'].strftime('%H:%M'),
                'Entropy': f"{key['entropy']:.2f}"
            })
        
        key_df = pd.DataFrame(key_data)
        
        st.dataframe(
            key_df,
            use_container_width=True,
            column_config={
                "Usage": st.column_config.ProgressColumn(
                    "Usage",
                    help="Key usage count vs limit",
                    min_value=0,
                    max_value=1000,
                    format="%d/1000",
                ),
                "Entropy": st.column_config.NumberColumn(
                    "Entropy",
                    help="Quantum entropy level",
                    format="%.2f",
                ),
            }
        )
    else:
        st.info("🔑 No quantum keys generated yet. Use 'Generate Quantum Key' to create keys.")
    
    # Quantum threat monitoring
    st.subheader("🛡️ Quantum Threat Detection")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Quantum attack attempts
        attack_types = ['Shor\'s Algorithm', 'Grover\'s Algorithm', 'Quantum Brute Force', 'Entanglement Attack']
        attempt_counts = [3, 7, 12, 2]
        
        fig = px.bar(
            x=attack_types,
            y=attempt_counts,
            title="Quantum Attack Attempts (24h)",
            color=attempt_counts,
            color_continuous_scale='Reds'
        )
        fig.update_layout(showlegend=False, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Quantum key strength distribution
        if st.session_state.quantum_keys:
            strengths = [key['strength'] for key in st.session_state.quantum_keys]
            strength_counts = pd.Series(strengths).value_counts()
            
            fig = px.pie(
                values=strength_counts.values,
                names=strength_counts.index,
                title="Quantum Key Strength Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Generate quantum keys to see strength distribution")
    
    # Quantum encryption performance
    st.subheader("⚡ Quantum Encryption Performance")
    
    # Generate sample performance data
    times = [(datetime.now() - timedelta(minutes=x)).strftime('%H:%M') for x in range(30, 0, -1)]
    encryption_times = [np.random.uniform(20, 80) for _ in times]
    decryption_times = [np.random.uniform(15, 60) for _ in times]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=times,
        y=encryption_times,
        mode='lines+markers',
        name='Encryption Time (ms)',
        line=dict(color='#667eea', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=times,
        y=decryption_times,
        mode='lines+markers',
        name='Decryption Time (ms)',
        line=dict(color='#FF6B6B', width=2)
    ))
    
    fig.update_layout(
        title="Quantum Encryption/Decryption Performance (30 min)",
        xaxis_title="Time",
        yaxis_title="Processing Time (ms)",
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Quantum key lifecycle
    st.subheader("🔄 Quantum Key Lifecycle Management")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**Key Generation**")
        if st.button("🎲 Generate Single Key", use_container_width=True):
            from app import generate_quantum_key
            new_key = generate_quantum_key()
            st.session_state.quantum_keys.append(new_key)
            st.success(f"✅ Generated key: {new_key['id']}")
            st.rerun()
        
        if st.button("🎲🎲 Generate 5 Keys", use_container_width=True):
            from app import generate_quantum_key
            for _ in range(5):
                st.session_state.quantum_keys.append(generate_quantum_key())
            st.success("✅ Generated 5 quantum keys")
            st.rerun()
    
    with col2:
        st.markdown("**Key Rotation**")
        rotation_interval = st.selectbox("Auto-rotation", ["1 hour", "4 hours", "12 hours", "24 hours"])
        
        if st.button("🔄 Rotate All Keys", use_container_width=True):
            # Simulate key rotation
            st.info("🔄 Rotating all quantum keys...")
            time.sleep(1)
            st.success("✅ Key rotation completed")
    
    with col3:
        st.markdown("**Key Cleanup**")
        cleanup_threshold = st.selectbox("Cleanup threshold", ["100 keys", "500 keys", "1000 keys"])
        
        if st.button("🧹 Cleanup Expired Keys", use_container_width=True):
            # Remove expired keys
            current_time = datetime.now()
            initial_count = len(st.session_state.quantum_keys)
            st.session_state.quantum_keys = [
                key for key in st.session_state.quantum_keys 
                if key['expires'] > current_time
            ]
            removed_count = initial_count - len(st.session_state.quantum_keys)
            st.success(f"✅ Removed {removed_count} expired keys")
            if removed_count > 0:
                st.rerun()

def render_encryption_analytics():
    """Detailed encryption analytics"""
    
    st.subheader("📊 Encryption Analytics")
    
    # Encryption statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Daily Encryptions", "2.4M", "156K")
    with col2:
        st.metric("Avg Encryption Time", "42ms", "-3ms")
    with col3:
        st.metric("Success Rate", "99.998%", "0.001%")
    with col4:
        st.metric("Quantum Resistance", "100%", "0%")
    
    # Encryption algorithm comparison
    algorithms = ['AES-256', 'RSA-4096', 'Quantum-Safe', 'Hybrid Classical-Quantum']
    performance = [95, 78, 88, 92]
    security = [85, 70, 98, 95]
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        name='Performance Score',
        x=algorithms,
        y=performance,
        marker_color='#4ECDC4'
    ))
    fig.add_trace(go.Bar(
        name='Security Score',
        x=algorithms,
        y=security,
        marker_color='#FF6B6B'
    ))
    
    fig.update_layout(
        title="Encryption Algorithm Comparison",
        xaxis_title="Algorithm",
        yaxis_title="Score",
        barmode='group'
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_quantum_research():
    """Quantum research and development dashboard"""
    
    st.subheader("🔬 Quantum R&D Dashboard")
    
    st.markdown("""
    **Current Quantum Research Areas:**
    - 🧬 Quantum Key Distribution (QKD) optimization
    - 🔗 Quantum entanglement for secure communications
    - 🚀 Post-quantum cryptography implementation
    - 🌐 Quantum network protocols for banking
    """)
    
    # Research progress
    research_areas = [
        ("QKD Optimization", 87, "On track"),
        ("Entanglement Protocols", 74, "In progress"),
        ("Post-Quantum Crypto", 92, "Near completion"),
        ("Quantum Networks", 45, "Early stage")
    ]
    
    for area, progress, status in research_areas:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.progress(progress / 100, text=f"{area}: {progress}%")
        with col2:
            if status == "Near completion":
                st.success(status)
            elif status == "On track":
                st.info(status)
            else:
                st.warning(status)
