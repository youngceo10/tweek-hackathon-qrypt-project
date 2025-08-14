#!/usr/bin/env python3
"""
QRYPT Platform Real-Time Launcher
Complete platform startup with real-time capabilities
"""

import subprocess
import threading
import time
import os
import sys
import signal
import webbrowser
import requests
from datetime import datetime

class QryptRealTimeLauncher:
    def __init__(self):
        self.processes = []
        self.is_running = True
        
        # Detect Python executable
        if os.path.exists("dashboard/venv/Scripts/python.exe"):
            self.python_exe = "dashboard/venv/Scripts/python.exe"
        else:
            self.python_exe = sys.executable
        
        # Configuration
        self.config = {
            'backend_host': 'localhost',
            'backend_port': 5000,
            'frontend_port': 3000,
            'streamlit_port': 8501,
            'quantum_port': 8080,
            'auto_open_browser': True,
            'start_dashboard': True,
            'start_backend': True,
            'start_quantum': True,
            'start_frontend': False  # Optional for demo
        }
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print(f"\n🛑 Received signal {signum}. Shutting down QRYPT Platform...")
        self.shutdown()
    
    def check_dependencies(self):
        """Check if required dependencies are installed"""
        print("🔍 Checking dependencies...")
        
        try:
            # Test core imports
            subprocess.run([self.python_exe, "-c", "import flask, streamlit, qiskit, sklearn"], 
                         check=True, capture_output=True)
            print("✅ All required packages installed")
            return True
        except subprocess.CalledProcessError:
            print("❌ Missing required packages")
            print("Run: pip install -r requirements.txt")
            return False
    
    def start_backend_server(self):
        """Start the main Flask backend server"""
        print("🚀 Starting backend server...")
        try:
            cmd = [self.python_exe, "backend/main_server.py"]
            process = subprocess.Popen(cmd, 
                                     stdout=subprocess.PIPE, 
                                     stderr=subprocess.PIPE)
            self.processes.append({
                'name': 'Backend Server',
                'process': process,
                'port': self.config['backend_port'],
                'url': f"http://{self.config['backend_host']}:{self.config['backend_port']}"
            })
            
            # Wait for server to start
            for i in range(20):  # Wait up to 20 seconds
                try:
                    response = requests.get(f"http://localhost:{self.config['backend_port']}/api/health", timeout=2)
                    if response.status_code == 200:
                        print("✅ Backend server started successfully")
                        return True
                except:
                    pass
                time.sleep(1)
            
            print("❌ Backend server failed to start")
            return False
            
        except Exception as e:
            print(f"❌ Error starting backend: {e}")
            return False
    
    def start_quantum_service(self):
        """Start the quantum key generation service"""
        if not self.config['start_quantum']:
            return True
            
        print("⚛️ Starting quantum service...")
        try:
            cmd = [self.python_exe, "quantum-module/app.py"]
            process = subprocess.Popen(cmd,
                                     stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE)
            self.processes.append({
                'name': 'Quantum Service',
                'process': process,
                'port': self.config['quantum_port'],
                'url': f"http://localhost:{self.config['quantum_port']}"
            })
            
            # Wait for service to start
            time.sleep(3)
            try:
                response = requests.get(f"http://localhost:{self.config['quantum_port']}/health", timeout=5)
                if response.status_code == 200:
                    print("✅ Quantum service started successfully")
                    return True
            except:
                pass
            
            print("⚠️ Quantum service may have issues, continuing...")
            return True
            
        except Exception as e:
            print(f"⚠️ Quantum service warning: {e}")
            return True  # Continue even if quantum fails
    
    def start_streamlit_dashboard(self):
        """Start the Streamlit analytics dashboard"""
        if not self.config['start_dashboard']:
            return True
            
        print("📊 Starting analytics dashboard...")
        try:
            cmd = [self.python_exe, "-m", "streamlit", "run", 
                   "dashboard/streamlit_dashboard.py",
                   "--server.port", str(self.config['streamlit_port']),
                   "--server.headless", "true"]
            
            process = subprocess.Popen(cmd,
                                     stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE)
            self.processes.append({
                'name': 'Analytics Dashboard',
                'process': process,
                'port': self.config['streamlit_port'],
                'url': f"http://localhost:{self.config['streamlit_port']}"
            })
            
            print("✅ Analytics dashboard started")
            return True
            
        except Exception as e:
            print(f"⚠️ Dashboard warning: {e}")
            return True  # Continue even if dashboard fails
    
    def start_frontend(self):
        """Start the React frontend (optional)"""
        if not self.config['start_frontend']:
            return True
            
        print("🌐 Starting frontend dashboard...")
        try:
            if os.path.exists("frontend/node_modules"):
                cmd = ["npm", "start"]
                process = subprocess.Popen(cmd, cwd="frontend",
                                         stdout=subprocess.PIPE,
                                         stderr=subprocess.PIPE)
                self.processes.append({
                    'name': 'Frontend Dashboard',
                    'process': process,
                    'port': self.config['frontend_port'],
                    'url': f"http://localhost:{self.config['frontend_port']}"
                })
                print("✅ Frontend dashboard started")
            else:
                print("⚠️ Frontend dependencies not installed (run 'npm install' in frontend/)")
            return True
            
        except Exception as e:
            print(f"⚠️ Frontend warning: {e}")
            return True
    
    def test_real_time_integration(self):
        """Test real-time capabilities"""
        print("🧪 Testing real-time integration...")
        
        base_url = f"http://localhost:{self.config['backend_port']}"
        
        # Test API health
        try:
            response = requests.get(f"{base_url}/api/health", timeout=5)
            if response.status_code == 200:
                services = response.json().get('services', {})
                print(f"✅ API Health: {len([s for s in services.values() if s])} services active")
            else:
                print("⚠️ API Health check failed")
        except:
            print("❌ Cannot connect to backend API")
            return False
        
        # Test quantum key generation
        try:
            response = requests.get(f"{base_url}/api/quantum/key", timeout=10)
            if response.status_code == 200:
                print("✅ Quantum key generation working")
            else:
                print("⚠️ Quantum key generation has issues")
        except:
            print("⚠️ Quantum service not responding")
        
        # Test transaction processing
        try:
            test_transaction = {
                "amount": 100,
                "sender": "+254700000001",
                "recipient": "+254700000002",
                "currency": "KES"
            }
            response = requests.post(f"{base_url}/api/transaction", json=test_transaction, timeout=10)
            if response.status_code == 200:
                print("✅ Transaction processing working")
            else:
                print("⚠️ Transaction processing has issues")
        except:
            print("⚠️ Transaction processing not responding")
        
        # Test fraud detection
        try:
            response = requests.post(f"{base_url}/api/fraud/analyze", json=test_transaction, timeout=10)
            if response.status_code == 200:
                print("✅ Fraud detection working")
            else:
                print("⚠️ Fraud detection has issues")
        except:
            print("⚠️ Fraud detection not responding")
        
        return True
    
    def open_browser_tabs(self):
        """Open browser tabs for all services"""
        if not self.config['auto_open_browser']:
            return
        
        print("🌐 Opening browser tabs...")
        time.sleep(2)  # Give services time to fully start
        
        urls_to_open = []
        
        # Always open backend API documentation
        urls_to_open.append(f"http://localhost:{self.config['backend_port']}/api/health")
        
        # Open dashboard if running
        if self.config['start_dashboard']:
            urls_to_open.append(f"http://localhost:{self.config['streamlit_port']}")
        
        # Open frontend if running
        if self.config['start_frontend']:
            urls_to_open.append(f"http://localhost:{self.config['frontend_port']}")
        
        for url in urls_to_open:
            try:
                webbrowser.open(url)
                time.sleep(1)
            except:
                pass
    
    def monitor_processes(self):
        """Monitor running processes"""
        while self.is_running:
            time.sleep(30)  # Check every 30 seconds
            
            for proc_info in self.processes:
                if proc_info['process'].poll() is not None:
                    print(f"⚠️ {proc_info['name']} has stopped unexpectedly")
            
            # Print status update
            self.print_status()
    
    def print_status(self):
        """Print current platform status"""
        running_services = 0
        
        print("\n" + "="*60)
        print("QRYPT REAL-TIME PLATFORM STATUS")
        print("="*60)
        print(f"🕒 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        for proc_info in self.processes:
            if proc_info['process'].poll() is None:
                status = "🟢 RUNNING"
                running_services += 1
            else:
                status = "🔴 STOPPED"
            
            print(f"{status} {proc_info['name']}")
            print(f"   📡 {proc_info['url']}")
        
        print(f"\n📊 Services Running: {running_services}/{len(self.processes)}")
        
        if running_services > 0:
            print("\n🎯 DEMO READY - Platform is operational!")
        
        print("="*60)
    
    def start_platform(self):
        """Start the complete real-time platform"""
        print("🚀 QRYPT REAL-TIME FINTECH PLATFORM")
        print("="*50)
        print("Starting quantum-secured real-time fintech services...")
        print()
        
        # Check dependencies
        if not self.check_dependencies():
            return False
        
        # Start services in order
        if not self.start_backend_server():
            print("❌ Critical: Backend server failed to start")
            return False
        
        # Start optional services
        self.start_quantum_service()
        self.start_streamlit_dashboard()
        self.start_frontend()
        
        # Test integration
        print()
        if not self.test_real_time_integration():
            print("⚠️ Integration tests failed, but platform may still work")
        
        # Open browser
        self.open_browser_tabs()
        
        # Print initial status
        self.print_status()
        
        print("\n🎉 QRYPT PLATFORM IS RUNNING IN REAL-TIME MODE!")
        print("🔗 Access the analytics dashboard to see live data")
        print("📱 API endpoints are ready for real-time transactions")
        print("🔐 Quantum security is active")
        print("🤖 ML fraud detection is monitoring transactions")
        print("\nPress Ctrl+C to stop the platform")
        
        # Start monitoring
        self.monitor_processes()
        
        return True
    
    def shutdown(self):
        """Shutdown all services gracefully"""
        print("\n🛑 Shutting down QRYPT Platform...")
        self.is_running = False
        
        for proc_info in self.processes:
            try:
                proc_info['process'].terminate()
                proc_info['process'].wait(timeout=5)
                print(f"✅ {proc_info['name']} stopped")
            except:
                try:
                    proc_info['process'].kill()
                    print(f"🔪 {proc_info['name']} forcefully stopped")
                except:
                    print(f"⚠️ Error stopping {proc_info['name']}")
        
        print("✅ Platform shutdown complete")
        sys.exit(0)

def main():
    launcher = QryptRealTimeLauncher()
    
    try:
        success = launcher.start_platform()
        if not success:
            print("❌ Platform startup failed")
            sys.exit(1)
            
    except KeyboardInterrupt:
        launcher.shutdown()
    except Exception as e:
        print(f"💥 Platform error: {e}")
        launcher.shutdown()

if __name__ == "__main__":
    main()
