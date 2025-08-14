# Mobile Money Simulator
"""
Simulates various mobile money platforms (M-Pesa, Orange Money, etc.)
Real-time transaction processing with ML-powered fraud detection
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

class MobileMoneySimulator:
    def __init__(self, platform="M-Pesa"):
        self.platform = platform
        self.transaction_fee_rate = 0.02  # 2% fee
        
    def process_payment(self, sender, recipient, amount, currency="KES"):
        """Simulate mobile money payment processing"""
        
        # Calculate fees
        transaction_fee = amount * self.transaction_fee_rate
        
        # Simulate processing delay
        import time
        import random
        processing_time = random.uniform(0.5, 3.0)  # 0.5-3 seconds
        
        # Simulate success/failure
        success_rate = 0.95  # 95% success rate
        is_successful = random.random() < success_rate
        
        transaction = {
            "platform": self.platform,
            "sender": sender,
            "recipient": recipient,
            "amount": amount,
            "currency": currency,
            "fee": transaction_fee,
            "processing_time": processing_time,
            "status": "success" if is_successful else "failed",
            "transaction_id": f"{self.platform.lower()}_{int(time.time())}_{random.randint(1000, 9999)}",
            "timestamp": time.time()
        }
        
        return transaction
    
    def check_balance(self, phone_number):
        """Simulate balance inquiry"""
        import random
        return {
            "phone_number": phone_number,
            "balance": random.uniform(100, 10000),
            "currency": "KES",
            "platform": self.platform
        }

# USSD Simulator
class USSDSimulator:
    def __init__(self):
        self.sessions = {}
        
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
            "message": "Welcome to Mobile Money\n1. Send Money\n2. Check Balance\n3. Buy Airtime",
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
        elif session["step"] == 2:
            session["data"]["recipient"] = user_input
            session["step"] = 3
            return {
                "message": "Enter amount:",
                "continue_session": True
            }
        # ... more USSD flow logic
        
        return {"message": "Thank you for using Mobile Money", "continue_session": False}
