"""
QRYPT Backend Main Server
========================

Flask-based backend server providing comprehensive fintech services for the QRYPT platform.

Features:
- Real-time transaction processing with WebSocket support
- Quantum key generation for enhanced security
- Machine learning fraud detection and analysis
- RESTful API endpoints for frontend integration
- Cross-origin resource sharing (CORS) enabled
- Integrated mobile money simulation for Ghana market
- Dashboard analytics and monitoring

Architecture:
- Flask: Main web framework for API endpoints
- Flask-SocketIO: Real-time bidirectional communication
- Quantum Module: Secure key generation using quantum principles
- ML Service: Fraud detection and mobile money simulation
- WebSocket: Real-time data streaming to frontend

API Endpoints:
- /api/payments/process: Process payment transactions
- /api/fraud/detect: Analyze transactions for fraud indicators
- /api/quantum/keys: Generate quantum security keys
- /api/analytics/*: Various analytics endpoints

@author QRYPT Development Team
@version 1.0.0
@license MIT
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import threading
import asyncio
import websockets
import json
import time
import random
from datetime import datetime
import logging
import os
import sys

# Configure comprehensive logging for debugging and monitoring
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Add module paths for custom quantum and ML services
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'quantum-module'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'ml-service'))

# Import quantum security modules with fallback handling
try:
    from quantum_key_generator import QuantumKeyGenerator
    from key_generation.key_service import KeyService
except ImportError:
    logger.warning("Quantum modules not found, using fallback")
    QuantumKeyGenerator = None
    KeyService = None

# Import ML and mobile money simulation modules with fallback handling
try:
    from llm_simulators.mobile_money_enhanced import MobileMoneySimulator, USSDSimulator
    from models.fraud_detector import FraudDetectionEngine, analyze_transaction_fraud
    from real_time_processor import RealTimeTransactionProcessor
except ImportError:
    logger.warning("ML service modules not found, using fallback")
    MobileMoneySimulator = None
    USSDSimulator = None
    FraudDetectionEngine = None
    analyze_transaction_fraud = None
    RealTimeTransactionProcessor = None

# Configure comprehensive logging for debugging and monitoring
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask application with security configuration
app = Flask(__name__)
app.config['SECRET_KEY'] = 'qrypt_fintech_secret_key_2024'  # Should be environment variable in production
CORS(app, origins="*")  # Configure appropriate origins for production
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

class QryptBackendServer:
    """
    Main backend server class orchestrating all QRYPT fintech services.
    
    Responsibilities:
    - Initialize and manage all service modules
    - Handle API routing and WebSocket connections
    - Coordinate real-time transaction processing
    - Manage quantum key generation and fraud detection
    - Provide analytics and monitoring capabilities
    """
    
    def __init__(self):
        """Initialize the QRYPT backend server with all required services."""
        self.app = app
        self.socketio = socketio
        self.quantum_generator = None
        self.key_service = None
        self.is_running = False
        self.connected_clients = set()
        
        # Initialize services and set up routing
        self.initialize_services()
        self.setup_routes()
        self.setup_websocket_handlers()
        
        # Start background services for real-time functionality
        self.start_background_services()
    
    def initialize_services(self):
        """Initialize all backend services"""
        try:
            # Initialize quantum key generator
            if QuantumKeyGenerator:
                self.quantum_generator = QuantumKeyGenerator()
                logger.info("Quantum key generator initialized")
            
            # Initialize key service
            if KeyService:
                self.key_service = KeyService()
                logger.info("Quantum key service initialized")
            
            # Initialize mobile money simulator
            if MobileMoneySimulator:
                self.mobile_money = MobileMoneySimulator("M-Pesa")
                logger.info("Mobile money simulator initialized")
            else:
                self.mobile_money = None
            
            # Initialize USSD simulator
            if USSDSimulator:
                self.ussd = USSDSimulator()
                logger.info("USSD simulator initialized")
            else:
                self.ussd = None
            
            # Initialize fraud detection engine
            if FraudDetectionEngine:
                self.fraud_detector = FraudDetectionEngine()
                logger.info("Fraud detection engine initialized")
            else:
                self.fraud_detector = None
            
            # Initialize real-time transaction processor
            if RealTimeTransactionProcessor:
                self.transaction_processor = RealTimeTransactionProcessor()
                self.transaction_processor.start_processing()
                logger.info("Real-time transaction processor initialized")
            else:
                self.transaction_processor = None
            
            logger.info("All services initialized successfully")
            
        except Exception as e:
            logger.error(f"Service initialization error: {e}")
    
    def setup_routes(self):
        """Setup RESTful API routes"""
        
        @app.route('/api/health', methods=['GET'])
        def health_check():
            """Health check endpoint"""
            return jsonify({
                'status': 'healthy',
                'timestamp': datetime.now().isoformat(),
                'services': {
                    'quantum_generator': self.quantum_generator is not None,
                    'fraud_detector': self.fraud_detector is not None,
                    'transaction_processor': self.transaction_processor is not None,
                    'mobile_money': self.mobile_money is not None
                }
            })
        
        @app.route('/api/transaction', methods=['POST'])
        def process_transaction():
            """Process a new transaction"""
            try:
                data = request.get_json()
                
                # Validate required fields
                required_fields = ['sender', 'recipient', 'amount']
                if not all(field in data for field in required_fields):
                    return jsonify({'error': 'Missing required fields'}), 400
                
                # Add metadata
                data['timestamp'] = time.time()
                data['platform'] = data.get('platform', 'QRYPT')
                
                # Process through mobile money simulator
                if self.mobile_money:
                    result = self.mobile_money.process_payment(
                        sender=data['sender'],
                        recipient=data['recipient'],
                        amount=data['amount'],
                        currency=data.get('currency', 'GHS'),
                        metadata=data.get('metadata', {})
                    )
                    
                    # Broadcast to connected clients
                    self.broadcast_transaction_update(result)
                    
                    return jsonify({
                        'success': True,
                        'transaction_id': result.transaction_id,
                        'status': result.status,
                        'amount': result.amount,
                        'fee': result.fee,
                        'risk_score': result.risk_score,
                        'timestamp': result.timestamp
                    })
                else:
                    return jsonify({'error': 'Mobile money service unavailable'}), 503
                    
            except Exception as e:
                logger.error(f"Transaction processing error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/balance/<phone_number>', methods=['GET'])
        def check_balance(phone_number):
            """Check account balance"""
            try:
                if self.mobile_money:
                    balance_info = self.mobile_money.check_balance(phone_number)
                    return jsonify(balance_info)
                else:
                    return jsonify({'error': 'Mobile money service unavailable'}), 503
            except Exception as e:
                logger.error(f"Balance check error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/quantum/key', methods=['GET'])
        def generate_quantum_key():
            """Generate a new quantum key"""
            try:
                if self.quantum_generator:
                    key_data = self.quantum_generator.generate_key()
                    return jsonify({
                        'success': True,
                        'key_id': key_data['key_id'],
                        'key_length': key_data['key_length'],
                        'entropy_bits': key_data['entropy_bits'],
                        'generation_time': key_data['generation_time'],
                        'created_at': key_data['created_at']
                    })
                else:
                    return jsonify({'error': 'Quantum service unavailable'}), 503
            except Exception as e:
                logger.error(f"Quantum key generation error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/quantum/stats', methods=['GET'])
        def quantum_stats():
            """Get quantum key generation statistics"""
            try:
                if self.quantum_generator:
                    stats = self.quantum_generator.get_statistics()
                    return jsonify(stats)
                else:
                    return jsonify({'error': 'Quantum service unavailable'}), 503
            except Exception as e:
                logger.error(f"Quantum stats error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/fraud/analyze', methods=['POST'])
        def analyze_fraud():
            """Analyze transaction for fraud"""
            try:
                data = request.get_json()
                
                if analyze_transaction_fraud:
                    result = analyze_transaction_fraud(data)
                    return jsonify(result)
                else:
                    return jsonify({'error': 'Fraud detection service unavailable'}), 503
            except Exception as e:
                logger.error(f"Fraud analysis error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/fraud/stats', methods=['GET'])
        def fraud_stats():
            """Get fraud detection statistics"""
            try:
                if self.fraud_detector:
                    stats = self.fraud_detector.get_fraud_statistics()
                    return jsonify(stats)
                else:
                    return jsonify({'error': 'Fraud detection service unavailable'}), 503
            except Exception as e:
                logger.error(f"Fraud stats error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/transaction/stats', methods=['GET'])
        def transaction_stats():
            """Get transaction statistics"""
            try:
                if self.mobile_money:
                    stats = self.mobile_money.get_transaction_stats()
                    return jsonify(stats)
                else:
                    return jsonify({'error': 'Mobile money service unavailable'}), 503
            except Exception as e:
                logger.error(f"Transaction stats error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/ussd/start', methods=['POST'])
        def start_ussd_session():
            """Start USSD session"""
            try:
                data = request.get_json()
                phone_number = data.get('phone_number')
                ussd_code = data.get('ussd_code', '*174#')
                
                if self.ussd and phone_number:
                    session = self.ussd.start_session(phone_number, ussd_code)
                    return jsonify(session)
                else:
                    return jsonify({'error': 'Invalid request or USSD service unavailable'}), 400
            except Exception as e:
                logger.error(f"USSD session error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/ussd/input', methods=['POST'])
        def process_ussd_input():
            """Process USSD input"""
            try:
                data = request.get_json()
                session_id = data.get('session_id')
                user_input = data.get('input')
                
                if self.ussd and session_id and user_input:
                    response = self.ussd.process_input(session_id, user_input)
                    return jsonify(response)
                else:
                    return jsonify({'error': 'Invalid request or USSD service unavailable'}), 400
            except Exception as e:
                logger.error(f"USSD input processing error: {e}")
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/dashboard/data', methods=['GET'])
        def dashboard_data():
            """Get comprehensive dashboard data"""
            try:
                data = {}
                
                # Get transaction stats
                if self.mobile_money:
                    data['transactions'] = self.mobile_money.get_transaction_stats()
                
                # Get fraud stats
                if self.fraud_detector:
                    data['fraud'] = self.fraud_detector.get_fraud_statistics()
                
                # Get quantum stats
                if self.quantum_generator:
                    data['quantum'] = self.quantum_generator.get_statistics()
                
                # Add system metrics
                data['system'] = {
                    'uptime': time.time() - getattr(self, 'start_time', time.time()),
                    'connected_clients': len(self.connected_clients),
                    'timestamp': time.time()
                }
                
                return jsonify(data)
            except Exception as e:
                logger.error(f"Dashboard data error: {e}")
                return jsonify({'error': str(e)}), 500
    
    def setup_websocket_handlers(self):
        """Setup WebSocket event handlers"""
        
        @socketio.on('connect')
        def handle_connect():
            """Handle client connection"""
            self.connected_clients.add(request.sid)
            logger.info(f"Client connected: {request.sid}. Total clients: {len(self.connected_clients)}")
            
            # Send welcome message with current stats
            emit('welcome', {
                'message': 'Connected to QRYPT Backend',
                'timestamp': datetime.now().isoformat(),
                'client_id': request.sid
            })
        
        @socketio.on('disconnect')
        def handle_disconnect():
            """Handle client disconnection"""
            self.connected_clients.discard(request.sid)
            logger.info(f"Client disconnected: {request.sid}. Total clients: {len(self.connected_clients)}")
        
        @socketio.on('subscribe_transactions')
        def handle_subscribe_transactions():
            """Subscribe to transaction updates"""
            emit('subscription_confirmed', {
                'type': 'transactions',
                'status': 'subscribed'
            })
        
        @socketio.on('subscribe_quantum')
        def handle_subscribe_quantum():
            """Subscribe to quantum key updates"""
            emit('subscription_confirmed', {
                'type': 'quantum',
                'status': 'subscribed'
            })
        
        @socketio.on('get_live_stats')
        def handle_get_live_stats():
            """Get live statistics"""
            try:
                stats = {}
                
                if self.mobile_money:
                    stats['transactions'] = self.mobile_money.get_transaction_stats()
                
                if self.fraud_detector:
                    stats['fraud'] = self.fraud_detector.get_fraud_statistics()
                
                if self.quantum_generator:
                    stats['quantum'] = self.quantum_generator.get_statistics()
                
                emit('live_stats', stats)
            except Exception as e:
                emit('error', {'message': str(e)})
    
    def broadcast_transaction_update(self, transaction):
        """Broadcast transaction update to all connected clients"""
        try:
            transaction_data = {
                'type': 'transaction_update',
                'data': {
                    'transaction_id': transaction.transaction_id,
                    'status': transaction.status,
                    'amount': transaction.amount,
                    'risk_score': transaction.risk_score,
                    'timestamp': transaction.timestamp
                }
            }
            
            socketio.emit('transaction_update', transaction_data)
            logger.info(f"Broadcasted transaction update: {transaction.transaction_id}")
            
        except Exception as e:
            logger.error(f"Broadcast error: {e}")
    
    def broadcast_quantum_update(self, key_data):
        """Broadcast quantum key update to all connected clients"""
        try:
            quantum_data = {
                'type': 'quantum_update',
                'data': key_data
            }
            
            socketio.emit('quantum_update', quantum_data)
            logger.info(f"Broadcasted quantum update: {key_data.get('key_id')}")
            
        except Exception as e:
            logger.error(f"Quantum broadcast error: {e}")
    
    def start_background_services(self):
        """Start background services"""
        self.is_running = True
        self.start_time = time.time()
        
        # Start quantum key generation service
        if self.quantum_generator:
            quantum_thread = threading.Thread(target=self._quantum_service_worker, daemon=True)
            quantum_thread.start()
            logger.info("Quantum service worker started")
        
        # Start metrics collection
        metrics_thread = threading.Thread(target=self._metrics_worker, daemon=True)
        metrics_thread.start()
        logger.info("Metrics worker started")
        
        # Start demo transaction generator
        demo_thread = threading.Thread(target=self._demo_transaction_worker, daemon=True)
        demo_thread.start()
        logger.info("Demo transaction worker started")
    
    def _quantum_service_worker(self):
        """Background worker for quantum key generation"""
        while self.is_running:
            try:
                if self.quantum_generator:
                    key_data = self.quantum_generator.generate_key()
                    self.broadcast_quantum_update(key_data)
                
                # Generate key every 15-30 seconds
                import random
                time.sleep(random.uniform(15, 30))
                
            except Exception as e:
                logger.error(f"Quantum service worker error: {e}")
                time.sleep(10)
    
    def _metrics_worker(self):
        """Background worker for metrics collection"""
        while self.is_running:
            try:
                # Collect and broadcast metrics every 10 seconds
                metrics = {}
                
                if self.mobile_money:
                    metrics['transactions'] = self.mobile_money.get_transaction_stats()
                
                if self.fraud_detector:
                    metrics['fraud'] = self.fraud_detector.get_fraud_statistics()
                
                if self.quantum_generator:
                    metrics['quantum'] = self.quantum_generator.get_statistics()
                
                metrics['system'] = {
                    'uptime': time.time() - self.start_time,
                    'connected_clients': len(self.connected_clients),
                    'timestamp': time.time()
                }
                
                socketio.emit('metrics_update', metrics)
                
                time.sleep(10)
                
            except Exception as e:
                logger.error(f"Metrics worker error: {e}")
                time.sleep(10)
    
    def _demo_transaction_worker(self):
        """Background worker for demo transactions"""
        while self.is_running:
            try:
                if self.mobile_money:
                    # Generate demo transaction every 30-60 seconds
                    users = list(self.mobile_money.active_users.keys())
                    
                    if len(users) >= 2:
                        sender = random.choice(users)
                        recipient = random.choice([u for u in users if u != sender])
                        amount = random.uniform(10, 500)
                        
                        transaction = self.mobile_money.process_payment(
                            sender=sender,
                            recipient=recipient,
                            amount=amount
                        )
                        
                        self.broadcast_transaction_update(transaction)
                        self.logger.info(f"Generated demo transaction: {transaction.transaction_id}")
                
                time.sleep(random.uniform(30, 60))
                
            except Exception as e:
                self.logger.error(f"Demo transaction worker error: {e}")
                time.sleep(30)
    
    def run(self, host='localhost', port=5000, debug=False):
        """Run the backend server"""
        logger.info(f"Starting QRYPT Backend Server on {host}:{port}")
        
        # Print available endpoints
        print("\n" + "="*60)
        print("QRYPT FINTECH BACKEND SERVER")
        print("="*60)
        print(f"Server URL: http://{host}:{port}")
        print("\nAvailable API Endpoints:")
        print("- GET  /api/health                    - Health check")
        print("- POST /api/transaction               - Process transaction")
        print("- GET  /api/balance/<phone_number>    - Check balance")
        print("- GET  /api/quantum/key               - Generate quantum key")
        print("- GET  /api/quantum/stats             - Quantum statistics")
        print("- POST /api/fraud/analyze             - Analyze fraud")
        print("- GET  /api/fraud/stats               - Fraud statistics")
        print("- GET  /api/transaction/stats         - Transaction statistics")
        print("- POST /api/ussd/start                - Start USSD session")
        print("- POST /api/ussd/input                - Process USSD input")
        print("- GET  /api/dashboard/data            - Dashboard data")
        print("\nWebSocket Events:")
        print("- connect/disconnect                  - Client connection")
        print("- subscribe_transactions              - Subscribe to transactions")
        print("- subscribe_quantum                   - Subscribe to quantum updates")
        print("- get_live_stats                      - Get live statistics")
        print("="*60)
        
        try:
            socketio.run(app, host=host, port=port, debug=debug, allow_unsafe_werkzeug=True)
        except KeyboardInterrupt:
            logger.info("Shutting down server...")
            self.is_running = False

# Global server instance
backend_server = QryptBackendServer()

if __name__ == "__main__":
    # Run the server
    backend_server.run(host='localhost', port=5000, debug=True)
