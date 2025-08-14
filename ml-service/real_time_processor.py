# Real-time Transaction Processing Engine
"""
High-performance transaction processing system with:
- Real-time fraud detection integration
- WebSocket broadcasting
- Transaction routing and validation
- Performance monitoring
- Event streaming
"""

import asyncio
import websockets
import json
import time
import threading
from datetime import datetime
from typing import Dict, List, Optional, Callable
from dataclasses import dataclass, asdict
import uuid
from concurrent.futures import ThreadPoolExecutor
import queue

# Import our ML fraud detector
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from fraud_detector import fraud_detector, analyze_transaction_fraud

@dataclass
class TransactionEvent:
    """Real-time transaction event"""
    event_id: str
    event_type: str  # 'transaction_initiated', 'fraud_check', 'completed', 'failed'
    transaction_id: str
    timestamp: float
    data: Dict
    processing_time_ms: float = 0

class TransactionProcessor:
    def __init__(self):
        self.processing_queue = queue.Queue()
        self.event_subscribers = []
        self.websocket_clients = set()
        self.metrics = {
            'total_processed': 0,
            'successful_transactions': 0,
            'fraud_blocked': 0,
            'average_processing_time': 0,
            'transactions_per_second': 0
        }
        self.is_running = False
        self.worker_threads = []
        self.performance_monitor = PerformanceMonitor()
        
        # Start processing threads
        self.start_processing()
    
    def start_processing(self):
        """Start the transaction processing engine"""
        self.is_running = True
        
        # Start worker threads
        for i in range(4):  # 4 worker threads
            thread = threading.Thread(target=self._process_transactions_worker, daemon=True)
            thread.start()
            self.worker_threads.append(thread)
        
        # Start metrics collector
        metrics_thread = threading.Thread(target=self._collect_metrics, daemon=True)
        metrics_thread.start()
        
        print("Transaction processing engine started with 4 worker threads")
    
    def submit_transaction(self, transaction_data: Dict) -> str:
        """Submit transaction for processing"""
        transaction_id = transaction_data.get('transaction_id', str(uuid.uuid4()))
        
        # Create transaction event
        event = TransactionEvent(
            event_id=str(uuid.uuid4()),
            event_type='transaction_initiated',
            transaction_id=transaction_id,
            timestamp=time.time(),
            data=transaction_data
        )
        
        # Add to processing queue
        self.processing_queue.put(event)
        
        # Notify subscribers
        self._notify_subscribers(event)
        
        return transaction_id
    
    def _process_transactions_worker(self):
        """Worker thread for processing transactions"""
        while self.is_running:
            try:
                # Get transaction from queue
                event = self.processing_queue.get(timeout=1)
                
                start_time = time.time()
                
                # Process the transaction
                result = self._process_single_transaction(event)
                
                processing_time = (time.time() - start_time) * 1000  # Convert to milliseconds
                
                # Update metrics
                self._update_metrics(result, processing_time)
                
                # Create completion event
                completion_event = TransactionEvent(
                    event_id=str(uuid.uuid4()),
                    event_type=result['status'],
                    transaction_id=event.transaction_id,
                    timestamp=time.time(),
                    data=result,
                    processing_time_ms=processing_time
                )
                
                # Notify subscribers
                self._notify_subscribers(completion_event)
                
                # Broadcast to WebSocket clients
                asyncio.create_task(self._broadcast_to_websockets(completion_event))
                
                self.processing_queue.task_done()
                
            except queue.Empty:
                continue
            except Exception as e:
                print(f"Transaction processing error: {e}")
    
    def _process_single_transaction(self, event: TransactionEvent) -> Dict:
        """Process a single transaction"""
        transaction_data = event.data
        
        try:
            # Step 1: Fraud detection
            fraud_result = analyze_transaction_fraud(transaction_data)
            
            # Create fraud check event
            fraud_event = TransactionEvent(
                event_id=str(uuid.uuid4()),
                event_type='fraud_check',
                transaction_id=event.transaction_id,
                timestamp=time.time(),
                data={
                    'fraud_probability': fraud_result['fraud_probability'],
                    'risk_level': fraud_result['risk_level']
                }
            )
            self._notify_subscribers(fraud_event)
            
            # Step 2: Risk-based routing
            if fraud_result['fraud_probability'] > 0.7:
                return {
                    'transaction_id': event.transaction_id,
                    'status': 'blocked',
                    'reason': 'High fraud risk detected',
                    'fraud_probability': fraud_result['fraud_probability'],
                    'risk_level': fraud_result['risk_level'],
                    'timestamp': time.time()
                }
            elif fraud_result['fraud_probability'] > 0.4:
                return {
                    'transaction_id': event.transaction_id,
                    'status': 'pending_review',
                    'reason': 'Manual review required',
                    'fraud_probability': fraud_result['fraud_probability'],
                    'risk_level': fraud_result['risk_level'],
                    'timestamp': time.time()
                }
            
            # Step 3: Process legitimate transaction
            result = self._execute_transaction(transaction_data)
            result.update({
                'fraud_probability': fraud_result['fraud_probability'],
                'risk_level': fraud_result['risk_level']
            })
            
            # Step 4: Update fraud detector
            fraud_detector.add_transaction(transaction_data)
            
            return result
            
        except Exception as e:
            return {
                'transaction_id': event.transaction_id,
                'status': 'failed',
                'reason': f'Processing error: {str(e)}',
                'timestamp': time.time()
            }
    
    def _execute_transaction(self, transaction_data: Dict) -> Dict:
        """Execute the actual transaction"""
        # Simulate transaction processing
        amount = transaction_data.get('amount', 0)
        sender = transaction_data.get('sender', '')
        recipient = transaction_data.get('recipient', '')
        
        # Simulate processing delay
        import random
        processing_delay = random.uniform(0.1, 0.5)
        time.sleep(processing_delay)
        
        # Simulate success/failure (95% success rate for low-risk transactions)
        is_successful = random.random() < 0.95
        
        if is_successful:
            return {
                'transaction_id': transaction_data.get('transaction_id'),
                'status': 'completed',
                'reason': 'Transaction completed successfully',
                'amount': amount,
                'sender': sender,
                'recipient': recipient,
                'fee': amount * 0.02,  # 2% fee
                'timestamp': time.time()
            }
        else:
            return {
                'transaction_id': transaction_data.get('transaction_id'),
                'status': 'failed',
                'reason': 'Insufficient funds or network error',
                'timestamp': time.time()
            }
    
    def _update_metrics(self, result: Dict, processing_time: float):
        """Update processing metrics"""
        self.metrics['total_processed'] += 1
        
        if result['status'] == 'completed':
            self.metrics['successful_transactions'] += 1
        elif result['status'] == 'blocked':
            self.metrics['fraud_blocked'] += 1
        
        # Update average processing time
        current_avg = self.metrics['average_processing_time']
        total = self.metrics['total_processed']
        self.metrics['average_processing_time'] = (current_avg * (total - 1) + processing_time) / total
    
    def _collect_metrics(self):
        """Collect performance metrics periodically"""
        last_count = 0
        
        while self.is_running:
            time.sleep(10)  # Collect metrics every 10 seconds
            
            current_count = self.metrics['total_processed']
            transactions_in_period = current_count - last_count
            self.metrics['transactions_per_second'] = transactions_in_period / 10
            
            last_count = current_count
            
            # Log metrics
            print(f"TPS: {self.metrics['transactions_per_second']:.1f}, "
                  f"Avg Processing: {self.metrics['average_processing_time']:.1f}ms, "
                  f"Success Rate: {self._get_success_rate():.1f}%")
    
    def _get_success_rate(self) -> float:
        """Calculate success rate"""
        total = self.metrics['total_processed']
        if total == 0:
            return 0
        return (self.metrics['successful_transactions'] / total) * 100
    
    def subscribe_to_events(self, callback: Callable[[TransactionEvent], None]):
        """Subscribe to transaction events"""
        self.event_subscribers.append(callback)
    
    def _notify_subscribers(self, event: TransactionEvent):
        """Notify all event subscribers"""
        for callback in self.event_subscribers:
            try:
                callback(event)
            except Exception as e:
                print(f"Event notification error: {e}")
    
    async def _broadcast_to_websockets(self, event: TransactionEvent):
        """Broadcast event to WebSocket clients"""
        if self.websocket_clients:
            message = json.dumps({
                'type': 'transaction_event',
                'event': asdict(event)
            })
            
            # Broadcast to all clients
            disconnected_clients = set()
            for client in self.websocket_clients:
                try:
                    await client.send(message)
                except websockets.exceptions.ConnectionClosed:
                    disconnected_clients.add(client)
            
            # Remove disconnected clients
            self.websocket_clients -= disconnected_clients
    
    async def websocket_handler(self, websocket, path):
        """Handle WebSocket connections"""
        self.websocket_clients.add(websocket)
        print(f"New WebSocket client connected. Total: {len(self.websocket_clients)}")
        
        try:
            # Send current metrics to new client
            await websocket.send(json.dumps({
                'type': 'metrics',
                'data': self.metrics
            }))
            
            async for message in websocket:
                # Handle incoming messages from clients
                try:
                    data = json.loads(message)
                    if data.get('type') == 'get_metrics':
                        await websocket.send(json.dumps({
                            'type': 'metrics',
                            'data': self.metrics
                        }))
                except json.JSONDecodeError:
                    await websocket.send(json.dumps({
                        'type': 'error',
                        'message': 'Invalid JSON'
                    }))
        finally:
            self.websocket_clients.remove(websocket)
            print(f"WebSocket client disconnected. Total: {len(self.websocket_clients)}")
    
    def get_metrics(self) -> Dict:
        """Get current processing metrics"""
        return {
            **self.metrics,
            'success_rate': self._get_success_rate(),
            'queue_size': self.processing_queue.qsize(),
            'active_clients': len(self.websocket_clients),
            'uptime_seconds': time.time() - getattr(self, 'start_time', time.time())
        }
    
    def shutdown(self):
        """Shutdown the processing engine"""
        self.is_running = False
        print("Transaction processing engine shutting down...")

class PerformanceMonitor:
    """Monitor system performance and transaction metrics"""
    
    def __init__(self):
        self.start_time = time.time()
        self.transaction_times = []
        self.fraud_detection_times = []
        
    def record_transaction_time(self, duration_ms: float):
        """Record transaction processing time"""
        self.transaction_times.append(duration_ms)
        
        # Keep only last 1000 records
        if len(self.transaction_times) > 1000:
            self.transaction_times = self.transaction_times[-1000:]
    
    def record_fraud_detection_time(self, duration_ms: float):
        """Record fraud detection time"""
        self.fraud_detection_times.append(duration_ms)
        
        # Keep only last 1000 records
        if len(self.fraud_detection_times) > 1000:
            self.fraud_detection_times = self.fraud_detection_times[-1000:]
    
    def get_performance_stats(self) -> Dict:
        """Get performance statistics"""
        import statistics
        
        stats = {
            'uptime_seconds': time.time() - self.start_time,
            'transaction_processing': {},
            'fraud_detection': {}
        }
        
        if self.transaction_times:
            stats['transaction_processing'] = {
                'average_ms': statistics.mean(self.transaction_times),
                'median_ms': statistics.median(self.transaction_times),
                'p95_ms': statistics.quantiles(self.transaction_times, n=20)[18] if len(self.transaction_times) > 20 else 0,
                'min_ms': min(self.transaction_times),
                'max_ms': max(self.transaction_times)
            }
        
        if self.fraud_detection_times:
            stats['fraud_detection'] = {
                'average_ms': statistics.mean(self.fraud_detection_times),
                'median_ms': statistics.median(self.fraud_detection_times),
                'p95_ms': statistics.quantiles(self.fraud_detection_times, n=20)[18] if len(self.fraud_detection_times) > 20 else 0
            }
        
        return stats

# Global transaction processor
transaction_processor = TransactionProcessor()

# Alias for backward compatibility
RealTimeTransactionProcessor = TransactionProcessor

# WebSocket server for real-time updates
async def start_transaction_websocket_server():
    """Start WebSocket server for real-time transaction updates"""
    return await websockets.serve(
        transaction_processor.websocket_handler,
        "localhost",
        8766
    )

if __name__ == "__main__":
    import asyncio
    
    print("Starting Real-time Transaction Processing Engine...")
    print("=================================================")
    
    # Test transaction processing
    test_transactions = [
        {
            'transaction_id': 'TEST001',
            'sender': '+233241234567',
            'recipient': '+233552345678',
            'amount': 150.0,
            'currency': 'GHS',
            'timestamp': time.time()
        },
        {
            'transaction_id': 'TEST002',
            'sender': '+233203456789',
            'recipient': '+233264567890',
            'amount': 7500.0,  # High amount - might trigger fraud detection
            'currency': 'GHS',
            'timestamp': time.time()
        }
    ]
    
    # Submit test transactions
    for transaction in test_transactions:
        transaction_id = transaction_processor.submit_transaction(transaction)
        print(f"Submitted transaction: {transaction_id}")
    
    # Wait for processing
    time.sleep(3)
    
    # Show metrics
    metrics = transaction_processor.get_metrics()
    print(f"\nProcessing Metrics:")
    print(f"Total Processed: {metrics['total_processed']}")
    print(f"Success Rate: {metrics['success_rate']:.1f}%")
    print(f"Average Processing Time: {metrics['average_processing_time']:.1f}ms")
    print(f"Transactions per Second: {metrics['transactions_per_second']:.1f}")
    
    # Keep running for WebSocket server
    print("\nStarting WebSocket server on ws://localhost:8766")
    asyncio.run(start_transaction_websocket_server())
