#!/usr/bin/env python3
"""
Quick start script for GhanaPay Elite Dashboard
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def start_dashboard():
    """Start the Streamlit dashboard"""
    print("🚀 Starting GhanaPay Elite Dashboard...")
    print("🌐 Dashboard will be available at: http://localhost:8501")
    print("🇬🇭 Welcome to Ghana's Premier Payment Analytics Platform!")
    
    os.system("streamlit run app.py --server.port 8501 --server.address 0.0.0.0")

if __name__ == "__main__":
    try:
        # Change to dashboard directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Install requirements
        install_requirements()
        
        # Start dashboard
        start_dashboard()
        
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped by user")
    except Exception as e:
        print(f"❌ Error starting dashboard: {e}")
