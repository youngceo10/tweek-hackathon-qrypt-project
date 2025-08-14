# QRYPT Fintech Platform Startup Script
"""
Comprehensive startup script for the QRYPT Fintech Platform
Launches all backend services and dashboard components
"""

import subprocess
import threading
import time
import os
import sys
import signal
import webbrowser
from datetime import datetime

class QryptPlatformLauncher:
    def __init__(self):
        self.processes = []
        self.is_running = True
        
        # Configuration
        self.config = {
            'backend_host': 'localhost',
            'backend_port': 5000,
            'streamlit_port': 8501,
            'quantum_port': 8765,
            'transaction_port': 8766,
            'auto_open_browser': True,
            'start_dashboard': True,
            'start_backend': True,
            'start_quantum_service': True
        }
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print(f"\nReceived signal {signum}. Shutting down QRYPT Platform...")
        self.shutdown()
    
    def check_dependencies(self):
        """Check if required dependencies are installed"""
        print("Checking dependencies...")
        
        required_packages = [
            'flask', 'streamlit', 'plotly', 'pandas', 'numpy',
            'scikit-learn', 'cryptography', 'websockets'
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                __import__(package)
                print(f"✓ {package}")
            except ImportError:
                missing_packages.append(package)
                print(f"✗ {package} - MISSING")
        
        if missing_packages:
            print(f"\nMissing packages: {', '.join(missing_packages)}")
            print("Please install missing packages:")
            print("pip install -r requirements.txt")
            return False
        
        print("All dependencies satisfied!")
        return True
    
    def start_backend_server(self):
        """Start the main backend server"""
        print("Starting QRYPT Backend Server...")
        
        try:
            backend_path = os.path.join(os.path.dirname(__file__), 'backend', 'main_server.py')
            
            if os.path.exists(backend_path):
                process = subprocess.Popen([
                    sys.executable, backend_path
                ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                
                self.processes.append(('Backend Server', process))
                print(f"✓ Backend server started on http://{self.config['backend_host']}:{self.config['backend_port']}")
                return True
            else:
                print(f"✗ Backend server file not found: {backend_path}")
                return False
                
        except Exception as e:
            print(f"✗ Failed to start backend server: {e}")
            return False
    
    def start_streamlit_dashboard(self):
        """Start the Streamlit dashboard"""
        print("Starting Streamlit Dashboard...")
        
        try:
            dashboard_path = os.path.join(os.path.dirname(__file__), 'dashboard', 'streamlit_dashboard.py')
            
            if os.path.exists(dashboard_path):
                process = subprocess.Popen([
                    sys.executable, '-m', 'streamlit', 'run', dashboard_path,
                    '--server.port', str(self.config['streamlit_port']),
                    '--server.headless', 'true',
                    '--server.enableCORS', 'false'
                ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                
                self.processes.append(('Streamlit Dashboard', process))
                print(f"✓ Streamlit dashboard started on http://localhost:{self.config['streamlit_port']}")
                return True
            else:
                print(f"✗ Dashboard file not found: {dashboard_path}")
                return False
                
        except Exception as e:
            print(f"✗ Failed to start Streamlit dashboard: {e}")
            return False
    
    def start_quantum_service(self):
        """Start the quantum key generation service"""
        print("Starting Quantum Key Service...")
        
        try:
            quantum_path = os.path.join(os.path.dirname(__file__), 'quantum-module', 'key_service.py')
            
            if os.path.exists(quantum_path):
                process = subprocess.Popen([
                    sys.executable, quantum_path
                ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                
                self.processes.append(('Quantum Service', process))
                print(f"✓ Quantum service started on ws://localhost:{self.config['quantum_port']}")
                return True
            else:
                print(f"✗ Quantum service file not found: {quantum_path}")
                return False
                
        except Exception as e:
            print(f"✗ Failed to start quantum service: {e}")
            return False
    
    def open_browser_tabs(self):
        """Open browser tabs for dashboard and API documentation"""
        if self.config['auto_open_browser']:
            print("Opening browser tabs...")
            
            # Wait a moment for services to start
            time.sleep(3)
            
            try:
                # Open Streamlit dashboard
                dashboard_url = f"http://localhost:{self.config['streamlit_port']}"
                webbrowser.open(dashboard_url)
                print(f"✓ Opened dashboard: {dashboard_url}")
                
                # Open backend API health check
                backend_url = f"http://{self.config['backend_host']}:{self.config['backend_port']}/api/health"
                webbrowser.open(backend_url)
                print(f"✓ Opened API health: {backend_url}")
                
            except Exception as e:
                print(f"✗ Failed to open browser: {e}")
    
    def monitor_processes(self):
        """Monitor running processes"""
        while self.is_running:
            time.sleep(10)  # Check every 10 seconds
            
            for name, process in self.processes[:]:  # Create a copy to iterate
                if process.poll() is not None:  # Process has terminated
                    return_code = process.returncode
                    print(f"⚠ {name} process terminated with code {return_code}")
                    
                    # Remove from process list
                    self.processes.remove((name, process))
                    
                    # Optionally restart critical services
                    if name == "Backend Server" and self.is_running:
                        print(f"🔄 Attempting to restart {name}...")
                        time.sleep(2)
                        self.start_backend_server()
    
    def print_status(self):
        """Print current platform status"""
        print("\n" + "="*60)
        print("QRYPT FINTECH PLATFORM STATUS")
        print("="*60)
        print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Running processes: {len(self.processes)}")
        
        for name, process in self.processes:
            status = "Running" if process.poll() is None else f"Stopped ({process.returncode})"
            print(f"- {name}: {status}")
        
        print("\nAccess Points:")
        print(f"- Dashboard: http://localhost:{self.config['streamlit_port']}")
        print(f"- Backend API: http://{self.config['backend_host']}:{self.config['backend_port']}")
        print(f"- API Health: http://{self.config['backend_host']}:{self.config['backend_port']}/api/health")
        print(f"- Quantum Service: ws://localhost:{self.config['quantum_port']}")
        print("\nPress Ctrl+C to shutdown all services")
        print("="*60)
    
    def start_platform(self):
        """Start the complete QRYPT platform"""
        print("🚀 Starting QRYPT Fintech Platform...")
        print("="*60)
        
        # Check dependencies
        if not self.check_dependencies():
            print("❌ Dependency check failed. Please install required packages.")
            return False
        
        success_count = 0
        total_services = 0
        
        # Start backend server
        if self.config['start_backend']:
            total_services += 1
            if self.start_backend_server():
                success_count += 1
        
        # Start quantum service
        if self.config['start_quantum_service']:
            total_services += 1
            if self.start_quantum_service():
                success_count += 1
        
        # Start dashboard
        if self.config['start_dashboard']:
            total_services += 1
            if self.start_streamlit_dashboard():
                success_count += 1
        
        print(f"\n✓ Started {success_count}/{total_services} services successfully")
        
        if success_count > 0:
            # Open browser tabs
            threading.Thread(target=self.open_browser_tabs, daemon=True).start()
            
            # Start process monitoring
            monitor_thread = threading.Thread(target=self.monitor_processes, daemon=True)
            monitor_thread.start()
            
            # Print status
            time.sleep(2)
            self.print_status()
            
            return True
        else:
            print("❌ Failed to start any services")
            return False
    
    def shutdown(self):
        """Shutdown all services"""
        self.is_running = False
        
        print("\n🛑 Shutting down QRYPT Platform...")
        
        for name, process in self.processes:
            try:
                print(f"Stopping {name}...")
                process.terminate()
                
                # Wait for graceful shutdown
                try:
                    process.wait(timeout=5)
                    print(f"✓ {name} stopped gracefully")
                except subprocess.TimeoutExpired:
                    # Force kill if necessary
                    process.kill()
                    print(f"⚠ {name} force stopped")
                    
            except Exception as e:
                print(f"✗ Error stopping {name}: {e}")
        
        self.processes.clear()
        print("✓ All services stopped")
        print("Thank you for using QRYPT Fintech Platform!")
    
    def wait_for_shutdown(self):
        """Wait for shutdown signal"""
        try:
            while self.is_running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.shutdown()

def main():
    """Main entry point"""
    launcher = QryptPlatformLauncher()
    
    if launcher.start_platform():
        launcher.wait_for_shutdown()
    else:
        print("Failed to start platform")
        sys.exit(1)

if __name__ == "__main__":
    main()
