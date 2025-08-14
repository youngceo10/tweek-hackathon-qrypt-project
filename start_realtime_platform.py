#!/usr/bin/env python3
"""
Real-time Platform Integration Script
Ensures all components are connected and working together
"""

import asyncio
import threading
import time
import requests
import json
import websocket
from datetime import datetime
import subprocess
import sys
import os

class QryptRealTimeIntegrator:
    def __init__(self):
        self.services = {
            'backend': {'port': 5000, 'status': 'stopped', 'process': None},
            'frontend': {'port': 3000, 'status': 'stopped', 'process': None},
            'quantum': {'port': 8080, 'status': 'stopped', 'process': None},
            'dashboard': {'port': 8501, 'status': 'stopped', 'process': None}
        }
        self.websocket_connections = {}
        self.real_time_data = {
            'transactions': [],
            'quantum_keys': [],
            'fraud_alerts': [],
            'system_metrics': {}
        }
    
    def start_backend_server(self):
        """Start the main backend server"""
        print("🚀 Starting backend server...")
        try:
            cmd = [sys.executable, "backend/main_server.py"]
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.services['backend']['process'] = process
            self.services['backend']['status'] = 'starting'
            
            # Wait for server to be ready
            time.sleep(5)
            if self.check_service_health('backend'):
                self.services['backend']['status'] = 'running'
                print("✅ Backend server started successfully")
                return True
            else:
                print("❌ Backend server failed to start")
                return False
        except Exception as e:
            print(f"❌ Error starting backend: {e}")
            return False
    
    def start_quantum_service(self):
        """Start the quantum key generation service"""
        print("⚛️ Starting quantum service...")
        try:
            cmd = [sys.executable, "quantum-module/app.py"]
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.services['quantum']['process'] = process
            self.services['quantum']['status'] = 'starting'
            
            time.sleep(3)
            if self.check_service_health('quantum'):
                self.services['quantum']['status'] = 'running'
                print("✅ Quantum service started successfully")
                return True
            else:
                print("❌ Quantum service failed to start")
                return False
        except Exception as e:
            print(f"❌ Error starting quantum service: {e}")
            return False
    
    def start_dashboard(self):
        """Start the Streamlit dashboard"""
        print("📊 Starting analytics dashboard...")
        try:
            cmd = [sys.executable, "-m", "streamlit", "run", "dashboard/streamlit_dashboard.py", "--server.port", "8501"]
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.services['dashboard']['process'] = process
            self.services['dashboard']['status'] = 'starting'
            
            time.sleep(5)
            if self.check_service_health('dashboard'):
                self.services['dashboard']['status'] = 'running'
                print("✅ Dashboard started successfully")
                return True
            else:
                print("❌ Dashboard failed to start")
                return False
        except Exception as e:
            print(f"❌ Error starting dashboard: {e}")
            return False
    
    def check_service_health(self, service_name):
        """Check if a service is healthy"""
        service = self.services[service_name]
        port = service['port']
        
        try:
            if service_name == 'backend':
                response = requests.get(f"http://localhost:{port}/api/health", timeout=5)
                return response.status_code == 200
            elif service_name == 'quantum':
                response = requests.get(f"http://localhost:{port}/health", timeout=5)
                return response.status_code == 200
            elif service_name == 'dashboard':
                response = requests.get(f"http://localhost:{port}", timeout=5)
                return response.status_code == 200
            else:
                return False
        except:
            return False
    
    def setup_websocket_connections(self):
        """Setup WebSocket connections for real-time data"""
        print("🔌 Setting up WebSocket connections...")
        
        try:
            # Connect to backend WebSocket
            self.websocket_connections['backend'] = websocket.WebSocket()
            self.websocket_connections['backend'].connect("ws://localhost:5000/socket.io/")
            print("✅ Connected to backend WebSocket")
            
            # Start WebSocket listeners in background threads
            threading.Thread(target=self.listen_backend_websocket, daemon=True).start()
            
        except Exception as e:
            print(f"⚠️ WebSocket setup warning: {e}")
    
    def listen_backend_websocket(self):
        """Listen for backend WebSocket messages"""
        try:
            ws = self.websocket_connections['backend']
            while True:
                message = ws.recv()
                data = json.loads(message)
                self.process_websocket_message(data)
        except Exception as e:
            print(f"WebSocket listener error: {e}")
    
    def process_websocket_message(self, data):
        """Process incoming WebSocket messages"""
        message_type = data.get('type', '')
        
        if message_type == 'transaction_update':
            self.real_time_data['transactions'].append(data)
            print(f"📱 New transaction: {data.get('amount', 'N/A')} {data.get('currency', 'GHS')}")
        
        elif message_type == 'quantum_key_generated':
            self.real_time_data['quantum_keys'].append(data)
            print(f"🔐 New quantum key generated: {data.get('key_id', 'N/A')}")
        
        elif message_type == 'fraud_alert':
            self.real_time_data['fraud_alerts'].append(data)
            print(f"🚨 Fraud alert: Risk level {data.get('risk_level', 'N/A')}")
        
        elif message_type == 'system_metrics':
            self.real_time_data['system_metrics'] = data
            print(f"📊 System metrics updated: CPU {data.get('cpu', 'N/A')}%")
    
    def test_integration(self):
        """Test integration between all components"""
        print("\n🧪 Testing real-time integration...")
        
        # Test 1: Backend API
        try:
            response = requests.get("http://localhost:5000/api/health")
            if response.status_code == 200:
                print("✅ Backend API responding")
            else:
                print("❌ Backend API not responding")
        except:
            print("❌ Backend API connection failed")
        
        # Test 2: Quantum key generation
        try:
            response = requests.get("http://localhost:5000/api/quantum/key")
            if response.status_code == 200:
                print("✅ Quantum key generation working")
            else:
                print("❌ Quantum key generation failed")
        except:
            print("❌ Quantum service connection failed")
        
        # Test 3: Fraud detection
        try:
            test_transaction = {
                "amount": 100,
                "sender": "+254700000001",
                "recipient": "+254700000002",
                "currency": "KES"
            }
            response = requests.post("http://localhost:5000/api/fraud/analyze", json=test_transaction)
            if response.status_code == 200:
                print("✅ Fraud detection working")
            else:
                print("❌ Fraud detection failed")
        except:
            print("❌ Fraud detection connection failed")
        
        # Test 4: Real-time transaction processing
        try:
            test_transaction = {
                "amount": 50,
                "sender": "+254700000001",
                "recipient": "+254700000002",
                "currency": "KES"
            }
            response = requests.post("http://localhost:5000/api/transaction", json=test_transaction)
            if response.status_code == 200:
                print("✅ Transaction processing working")
            else:
                print("❌ Transaction processing failed")
        except:
            print("❌ Transaction processing connection failed")
    
    def simulate_real_time_activity(self):
        """Simulate real-time platform activity"""
        print("\n🎬 Starting real-time activity simulation...")
        
        def generate_transactions():
            while True:
                try:
                    transaction = {
                        "amount": 50 + (time.time() % 200),
                        "sender": f"+254700000{int(time.time()) % 10:03d}",
                        "recipient": f"+254700000{int(time.time() + 1) % 10:03d}",
                        "currency": "KES"
                    }
                    requests.post("http://localhost:5000/api/transaction", json=transaction, timeout=5)
                    time.sleep(10)  # New transaction every 10 seconds
                except:
                    pass
        
        def generate_quantum_keys():
            while True:
                try:
                    requests.get("http://localhost:5000/api/quantum/key", timeout=5)
                    time.sleep(15)  # New key every 15 seconds
                except:
                    pass
        
        # Start simulation threads
        threading.Thread(target=generate_transactions, daemon=True).start()
        threading.Thread(target=generate_quantum_keys, daemon=True).start()
        
        print("✅ Real-time simulation started")
    
    def print_status(self):
        """Print current platform status"""
        print("\n" + "="*60)
        print("QRYPT PLATFORM STATUS")
        print("="*60)
        
        for service_name, service in self.services.items():
            status_emoji = "✅" if service['status'] == 'running' else "❌" if service['status'] == 'stopped' else "⏳"
            print(f"{status_emoji} {service_name.upper()}: {service['status']} (port {service['port']})")
        
        print("\nREAL-TIME DATA:")
        print(f"📱 Transactions: {len(self.real_time_data['transactions'])}")
        print(f"🔐 Quantum Keys: {len(self.real_time_data['quantum_keys'])}")
        print(f"🚨 Fraud Alerts: {len(self.real_time_data['fraud_alerts'])}")
        
        print("\nACCESS URLS:")
        print("🖥️  Backend API: http://localhost:5000")
        print("🌐 Frontend Dashboard: http://localhost:3000")
        print("⚛️  Quantum Service: http://localhost:8080")
        print("📊 Analytics Dashboard: http://localhost:8501")
        print("="*60)
    
    def start_platform(self):
        """Start the complete platform with real-time capabilities"""
        print("🚀 STARTING QRYPT REAL-TIME PLATFORM")
        print("="*50)
        
        # Start services in order
        if not self.start_backend_server():
            print("❌ Platform startup failed at backend")
            return False
        
        if not self.start_quantum_service():
            print("⚠️ Quantum service failed, continuing with backend only")
        
        if not self.start_dashboard():
            print("⚠️ Dashboard failed, continuing with core services")
        
        # Setup real-time connections
        time.sleep(2)
        self.setup_websocket_connections()
        
        # Test integration
        time.sleep(3)
        self.test_integration()
        
        # Start simulations
        self.simulate_real_time_activity()
        
        # Show status
        self.print_status()
        
        print("\n🎉 QRYPT PLATFORM IS RUNNING IN REAL-TIME MODE!")
        print("Press Ctrl+C to stop the platform")
        
        return True
    
    def shutdown(self):
        """Shutdown all services"""
        print("\n🛑 Shutting down QRYPT platform...")
        
        for service_name, service in self.services.items():
            if service['process']:
                try:
                    service['process'].terminate()
                    service['status'] = 'stopped'
                    print(f"✅ {service_name} stopped")
                except:
                    print(f"⚠️ Error stopping {service_name}")
        
        print("✅ Platform shutdown complete")

def main():
    integrator = QryptRealTimeIntegrator()
    
    try:
        if integrator.start_platform():
            # Keep the platform running
            while True:
                time.sleep(30)
                integrator.print_status()
        
    except KeyboardInterrupt:
        integrator.shutdown()
    except Exception as e:
        print(f"Platform error: {e}")
        integrator.shutdown()

if __name__ == "__main__":
    main()
