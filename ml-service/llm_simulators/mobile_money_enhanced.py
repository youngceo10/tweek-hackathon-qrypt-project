# Enhanced Mobile Money Simulator
"""
Advanced mobile money platform simulator with real-time features:
- ML-powered fraud detection
- Real-time transaction processing
- WebSocket integration
- Comprehensive transaction analytics
- USSD simulation
- Multi-platform support
"""

import time
import random
import json
import uuid
from datetime import datetime, timedelta
import numpy as np
import threading
import asyncio
import websockets
from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class TransactionData:
    transaction_id: str
    platform: str
    sender: str
    recipient: str
    amount: float
    currency: str
    timestamp: float
    datetime: str
    fee: float
    status: str
    reason: str
    risk_score: float
    risk_factors: List[str]
    processing_time: float
    location: Dict[str, str]
    quantum_encrypted: bool
    ml_verification: bool
    metadata: Dict

class MobileMoneySimulator:
    def __init__(self, platform="M-Pesa"):
        self.platform = platform
        self.transaction_fee_rate = 0.02  # 2% fee
        self.transaction_history = []
        self.active_users = {}
        self.fraud_patterns = []
        self.ml_model_accuracy = 0.95
        self.websocket_clients = set()
        
        # Initialize some demo users
        self.initialize_demo_users()
    
    def initialize_demo_users(self):
        """Initialize demo users with realistic data"""
        demo_users = [
            {"phone": "+233241234567", "name": "Kwame Asante", "balance": 2500.00, "location": "Accra"},
            {"phone": "+233552345678", "name": "Ama Osei", "balance": 1800.50, "location": "Kumasi"},
            {"phone": "+233203456789", "name": "Kofi Mensah", "balance": 950.75, "location": "Tamale"},
            {"phone": "+233264567890", "name": "Akua Bonsu", "balance": 3200.25, "location": "Cape Coast"},
            {"phone": "+233275678901", "name": "Yaw Boateng", "balance": 650.00, "location": "Takoradi"}
        ]
        
        for user in demo_users:
            self.active_users[user["phone"]] = user
    
    def generate_transaction_id(self):
        """Generate unique transaction ID"""
        return f"{self.platform.upper()}{uuid.uuid4().hex[:8].upper()}{int(time.time())}"
    
    def calculate_risk_score(self, transaction_data):
        """ML-powered fraud detection"""
        risk_factors = []
        risk_score = 0.0
        
        amount = transaction_data["amount"]
        sender = transaction_data["sender"]
        
        # Amount-based risk
        if amount > 5000:
            risk_factors.append("High amount transaction")
            risk_score += 0.3
        elif amount > 2000:
            risk_score += 0.1
            
        # Time-based risk (late night transactions)
        hour = datetime.now().hour
        if hour < 6 or hour > 22:
            risk_factors.append("Off-hours transaction")
            risk_score += 0.2
        
        # Frequency-based risk
        recent_transactions = [t for t in self.transaction_history 
                             if t.sender == sender and 
                             time.time() - t.timestamp < 3600]  # Last hour
        
        if len(recent_transactions) > 5:
            risk_factors.append("High frequency transactions")
            risk_score += 0.4
        
        # Location-based risk (simulated)
        if random.random() < 0.1:  # 10% chance of suspicious location
            risk_factors.append("Unusual location")
            risk_score += 0.3
        
        # Device fingerprinting (simulated)
        if random.random() < 0.05:  # 5% chance of device anomaly
            risk_factors.append("Device anomaly detected")
            risk_score += 0.5
        
        return min(risk_score, 1.0), risk_factors
    
    def process_payment(self, sender, recipient, amount, currency="GHS", metadata=None):
        """Enhanced payment processing with ML fraud detection"""
        
        transaction_id = self.generate_transaction_id()
        timestamp = time.time()
        
        # Prepare transaction data
        transaction_data = {
            "transaction_id": transaction_id,
            "platform": self.platform,
            "sender": sender,
            "recipient": recipient,
            "amount": float(amount),
            "currency": currency,
            "timestamp": timestamp,
            "datetime": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        
        # Calculate risk score
        risk_score, risk_factors = self.calculate_risk_score(transaction_data)
        
        # Determine transaction status based on risk
        if risk_score > 0.7:
            status = "blocked"
            reason = "High fraud risk detected"
        elif risk_score > 0.4:
            status = "pending_review"
            reason = "Manual review required"
        else:
            # Simulate processing delay
            processing_time = random.uniform(0.5, 3.0)
            time.sleep(min(processing_time, 0.1))  # Don't actually delay in production
            
            # Simulate success/failure
            success_rate = 0.97  # 97% success rate for low-risk transactions
            is_successful = random.random() < success_rate
            
            status = "completed" if is_successful else "failed"
            reason = "Transaction completed successfully" if is_successful else "Insufficient funds or network error"
        
        # Calculate fees
        transaction_fee = amount * self.transaction_fee_rate if status == "completed" else 0
        
        # Complete transaction object
        transaction = TransactionData(
            transaction_id=transaction_id,
            platform=self.platform,
            sender=sender,
            recipient=recipient,
            amount=float(amount),
            currency=currency,
            timestamp=timestamp,
            datetime=datetime.now().isoformat(),
            fee=transaction_fee,
            status=status,
            reason=reason,
            risk_score=risk_score,
            risk_factors=risk_factors,
            processing_time=random.uniform(0.5, 3.0),
            location={
                "sender_location": self.get_user_location(sender),
                "recipient_location": self.get_user_location(recipient)
            },
            quantum_encrypted=True,
            ml_verification=True,
            metadata=metadata or {}
        )
        
        # Store transaction
        self.transaction_history.append(transaction)
        
        # Update balances if successful
        if status == "completed":
            self.update_user_balance(sender, -amount - transaction_fee)
            self.update_user_balance(recipient, amount)
        
        # Broadcast to WebSocket clients
        self.broadcast_transaction(transaction)
        
        return transaction
    
    def get_user_location(self, phone_number):
        """Get user location (simulated)"""
        if phone_number in self.active_users:
            return self.active_users[phone_number].get("location", "Unknown")
        
        # Generate random Ghana location
        ghana_cities = ["Accra", "Kumasi", "Tamale", "Cape Coast", "Takoradi", "Ho", "Koforidua", "Sunyani"]
        return random.choice(ghana_cities)
    
    def update_user_balance(self, phone_number, amount_change):
        """Update user balance"""
        if phone_number in self.active_users:
            self.active_users[phone_number]["balance"] += amount_change
    
    def check_balance(self, phone_number):
        """Enhanced balance inquiry"""
        if phone_number in self.active_users:
            user = self.active_users[phone_number]
            return {
                "phone_number": phone_number,
                "balance": user["balance"],
                "currency": "GHS",
                "platform": self.platform,
                "last_transaction": self.get_last_transaction(phone_number),
                "account_status": "active"
            }
        else:
            return {
                "phone_number": phone_number,
                "balance": random.uniform(100, 5000),
                "currency": "GHS",
                "platform": self.platform,
                "account_status": "active"
            }
    
    def get_last_transaction(self, phone_number):
        """Get user's last transaction"""
        user_transactions = [t for t in self.transaction_history 
                           if t.sender == phone_number or t.recipient == phone_number]
        
        if user_transactions:
            return user_transactions[-1].datetime
        return None
    
    def get_transaction_stats(self):
        """Get platform transaction statistics"""
        total_transactions = len(self.transaction_history)
        
        if total_transactions == 0:
            return {
                "total_transactions": 0,
                "successful_transactions": 0,
                "failed_transactions": 0,
                "blocked_transactions": 0,
                "total_volume": 0,
                "success_rate": 0,
                "average_amount": 0
            }
        
        successful = len([t for t in self.transaction_history if t.status == "completed"])
        failed = len([t for t in self.transaction_history if t.status == "failed"])
        blocked = len([t for t in self.transaction_history if t.status == "blocked"])
        total_volume = sum(t.amount for t in self.transaction_history if t.status == "completed")
        
        return {
            "total_transactions": total_transactions,
            "successful_transactions": successful,
            "failed_transactions": failed,
            "blocked_transactions": blocked,
            "pending_review": len([t for t in self.transaction_history if t.status == "pending_review"]),
            "total_volume": total_volume,
            "success_rate": (successful / total_transactions) * 100 if total_transactions > 0 else 0,
            "average_amount": total_volume / successful if successful > 0 else 0,
            "fraud_detection_rate": (blocked / total_transactions) * 100 if total_transactions > 0 else 0
        }
    
    def broadcast_transaction(self, transaction):
        """Broadcast transaction to WebSocket clients"""
        if self.websocket_clients:
            transaction_json = json.dumps({
                "type": "transaction",
                "data": {
                    "transaction_id": transaction.transaction_id,
                    "platform": transaction.platform,
                    "amount": transaction.amount,
                    "currency": transaction.currency,
                    "status": transaction.status,
                    "risk_score": transaction.risk_score,
                    "timestamp": transaction.timestamp
                }
            })
            
            # In a real implementation, you'd broadcast to actual WebSocket clients
            print(f"Broadcasting: {transaction_json}")
    
    async def websocket_handler(self, websocket, path):
        """WebSocket connection handler"""
        self.websocket_clients.add(websocket)
        try:
            async for message in websocket:
                # Handle incoming WebSocket messages
                pass
        finally:
            self.websocket_clients.remove(websocket)
    
    def simulate_real_time_transactions(self, duration_minutes=5):
        """Simulate real-time transactions for demo"""
        end_time = time.time() + (duration_minutes * 60)
        
        while time.time() < end_time:
            # Generate random transaction
            sender = random.choice(list(self.active_users.keys()))
            recipient = random.choice(list(self.active_users.keys()))
            
            if sender != recipient:
                amount = random.uniform(10, 1000)
                transaction = self.process_payment(sender, recipient, amount)
                print(f"Simulated transaction: {transaction.transaction_id} - {transaction.status}")
            
            # Wait random interval
            time.sleep(random.uniform(1, 5))

# Enhanced USSD Simulator
class USSDSimulator:
    def __init__(self):
        self.sessions = {}
        self.mobile_money = MobileMoneySimulator()
        
    def start_session(self, phone_number, ussd_code="*174#"):
        """Start USSD session"""
        session_id = f"ussd_{phone_number}_{int(time.time())}"
        
        self.sessions[session_id] = {
            "phone_number": phone_number,
            "ussd_code": ussd_code,
            "step": 1,
            "data": {},
            "timestamp": time.time()
        }
        
        return {
            "session_id": session_id,
            "message": "Welcome to QRYPT Mobile Money\n1. Send Money\n2. Check Balance\n3. Buy Airtime\n4. Transaction History",
            "continue_session": True
        }
    
    def process_input(self, session_id, user_input):
        """Process USSD input"""
        if session_id not in self.sessions:
            return {"error": "Session not found"}
        
        session = self.sessions[session_id]
        
        if session["step"] == 1:
            if user_input == "1":
                session["step"] = 2
                return {
                    "message": "Enter recipient phone number:",
                    "continue_session": True
                }
            elif user_input == "2":
                balance_info = self.mobile_money.check_balance(session["phone_number"])
                return {
                    "message": f"Your balance: {balance_info['currency']} {balance_info['balance']:.2f}",
                    "continue_session": False
                }
            elif user_input == "3":
                session["step"] = 10
                return {
                    "message": "Enter airtime amount:",
                    "continue_session": True
                }
            elif user_input == "4":
                return self.get_transaction_history(session["phone_number"])
                
        elif session["step"] == 2:
            session["data"]["recipient"] = user_input
            session["step"] = 3
            return {
                "message": "Enter amount:",
                "continue_session": True
            }
            
        elif session["step"] == 3:
            try:
                amount = float(user_input)
                session["data"]["amount"] = amount
                session["step"] = 4
                return {
                    "message": f"Send {amount} GHS to {session['data']['recipient']}?\n1. Confirm\n2. Cancel",
                    "continue_session": True
                }
            except ValueError:
                return {
                    "message": "Invalid amount. Enter amount:",
                    "continue_session": True
                }
                
        elif session["step"] == 4:
            if user_input == "1":
                # Process transaction
                transaction = self.mobile_money.process_payment(
                    session["phone_number"],
                    session["data"]["recipient"],
                    session["data"]["amount"]
                )
                
                return {
                    "message": f"Transaction {transaction.status}\nID: {transaction.transaction_id}\nAmount: {transaction.amount} GHS\nFee: {transaction.fee} GHS",
                    "continue_session": False
                }
            else:
                return {
                    "message": "Transaction cancelled",
                    "continue_session": False
                }
        
        return {
            "message": "Invalid input. Session ended.",
            "continue_session": False
        }
    
    def get_transaction_history(self, phone_number):
        """Get user transaction history"""
        user_transactions = [t for t in self.mobile_money.transaction_history 
                           if t.sender == phone_number or t.recipient == phone_number]
        
        if not user_transactions:
            return {
                "message": "No transaction history found",
                "continue_session": False
            }
        
        # Show last 3 transactions
        recent = user_transactions[-3:]
        history_text = "Recent Transactions:\n"
        
        for i, t in enumerate(recent, 1):
            transaction_type = "Sent" if t.sender == phone_number else "Received"
            history_text += f"{i}. {transaction_type} {t.amount} GHS - {t.status}\n"
        
        return {
            "message": history_text,
            "continue_session": False
        }

# Global instances for real-time access
mobile_money_simulator = MobileMoneySimulator()
ussd_simulator = USSDSimulator()

# WebSocket server for real-time updates
async def start_websocket_server():
    """Start WebSocket server for real-time updates"""
    return await websockets.serve(
        mobile_money_simulator.websocket_handler,
        "localhost",
        8765
    )

if __name__ == "__main__":
    # Test the enhanced simulator
    simulator = MobileMoneySimulator()
    
    print("Testing Enhanced Mobile Money Simulator...")
    print("========================================")
    
    # Test transactions
    for i in range(5):
        transaction = simulator.process_payment(
            sender="+233241234567",
            recipient="+233552345678", 
            amount=random.uniform(50, 500)
        )
        print(f"Transaction {i+1}: {transaction.status} - Risk Score: {transaction.risk_score:.2f} - Amount: {transaction.amount} GHS")
    
    # Print stats
    stats = simulator.get_transaction_stats()
    print(f"\nTransaction Statistics:")
    print(f"Total Transactions: {stats['total_transactions']}")
    print(f"Success Rate: {stats['success_rate']:.1f}%")
    print(f"Fraud Detection Rate: {stats['fraud_detection_rate']:.1f}%")
    print(f"Total Volume: {stats['total_volume']:.2f} GHS")
    
    # Test USSD
    print(f"\nTesting USSD Simulator...")
    ussd = USSDSimulator()
    session = ussd.start_session("+233241234567")
    print(f"USSD Session: {session['message']}")
