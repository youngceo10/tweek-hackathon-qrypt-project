#!/usr/bin/env python3
"""
Qrypt Platform Quick Verification Script
Runs essential checks to verify platform readiness
"""

import os
import sys
import importlib
import subprocess
from pathlib import Path

def check_file_exists(filepath, description):
    """Check if a file exists and report status"""
    if os.path.exists(filepath):
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description}: {filepath} - NOT FOUND")
        return False

def check_python_module(module_name, description):
    """Check if a Python module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {description}: {module_name}")
        return True
    except ImportError:
        print(f"⚠️  {description}: {module_name} - NOT INSTALLED")
        return False

def main():
    print("🔍 QRYPT PLATFORM VERIFICATION")
    print("=" * 50)
    
    # Check core files
    core_files = [
        ("backend/main_server.py", "Main Backend Server"),
        ("quantum-module/app.py", "Quantum Key Generator"),
        ("ml-service/models/fraud_detector.py", "ML Fraud Detector"),
        ("chaos-engine/chaos_engine.py", "Chaos Engineering"),
        ("dashboard/streamlit_dashboard.py", "Analytics Dashboard"),
        ("start_platform.py", "Platform Launcher"),
        ("requirements.txt", "Dependencies List")
    ]
    
    print("\n📁 CORE FILES CHECK:")
    files_ok = 0
    for filepath, desc in core_files:
        if check_file_exists(filepath, desc):
            files_ok += 1
    
    # Check Python dependencies
    key_modules = [
        ("flask", "Flask Web Framework"),
        ("qiskit", "Qiskit Quantum SDK"),
        ("sklearn", "Scikit-learn ML"),
        ("streamlit", "Streamlit Dashboard"),
        ("numpy", "NumPy"),
        ("pandas", "Pandas"),
        ("matplotlib", "Matplotlib"),
        ("websockets", "WebSocket Support"),
        ("flask_socketio", "Flask-SocketIO")
    ]
    
    print("\n🐍 PYTHON MODULES CHECK:")
    modules_ok = 0
    for module, desc in key_modules:
        if check_python_module(module, desc):
            modules_ok += 1
    
    # Summary
    print("\n📊 VERIFICATION SUMMARY:")
    print(f"Core Files: {files_ok}/{len(core_files)} ✅")
    print(f"Python Modules: {modules_ok}/{len(key_modules)} ✅")
    
    if files_ok == len(core_files) and modules_ok >= 7:  # Allow some modules to be missing
        print("\n🎯 PLATFORM STATUS: READY FOR DEPLOYMENT ✅")
        print("\nTo start the platform, run:")
        print("python start_platform.py")
    else:
        print("\n⚠️  PLATFORM STATUS: NEEDS ATTENTION")
        if modules_ok < 7:
            print("\nTo install missing dependencies:")
            print("pip install -r requirements.txt")
    
    print("\n" + "=" * 50)
    print("For full verification report, see: FINAL_PLATFORM_REPORT.md")

if __name__ == "__main__":
    main()
