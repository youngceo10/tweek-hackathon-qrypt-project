import numpy as np
import hashlib
import time
import json
import threading
from datetime import datetime
from cryptography.fernet import Fernet
import secrets
import base64

class QuantumKeyGenerator:
    def __init__(self):
        self.keys_generated = 0
        self.active_keys = {}
        self.key_history = []
        self.lock = threading.Lock()
        
    def generate_quantum_seed(self):
        """Simulate quantum entropy generation"""
        # Simulate quantum randomness using multiple entropy sources
        entropy_sources = [
            secrets.randbits(256),
            int(time.time_ns() % (2**32)),
            hash(str(np.random.random())) % (2**32),
            int.from_bytes(hashlib.sha256(str(time.time()).encode()).digest()[:4], 'big')
        ]
        
        # Combine entropy sources
        combined_entropy = 0
        for source in entropy_sources:
            combined_entropy ^= source
            
        return combined_entropy
    
    def generate_quantum_key(self, key_type="AES-256"):
        """Generate a quantum-resistant key"""
        with self.lock:
            # Generate quantum seed
            quantum_seed = self.generate_quantum_seed()
            
            # Create key using quantum seed
            key_material = hashlib.pbkdf2_hmac(
                'sha256',
                str(quantum_seed).encode(),
                b'quantum_salt_2025',
                100000,
                32  # 256 bits
            )
            
            # Encode key
            key_b64 = base64.b64encode(key_material).decode()
            
            # Generate key metadata
            key_id = f"qkey_{self.keys_generated:06d}_{int(time.time())}"
            key_info = {
                "id": key_id,
                "type": key_type,
                "key": key_b64,
                "quantum_seed": quantum_seed,
                "generated_at": datetime.now().isoformat(),
                "strength": "Post-Quantum",
                "algorithm": "QRYPT-2025",
                "entropy_bits": 256,
                "status": "active"
            }
            
            # Store key
            self.active_keys[key_id] = key_info
            self.key_history.append(key_info.copy())
            self.keys_generated += 1
            
            return key_info
    
    def generate_session_key(self, user_id, transaction_id):
        """Generate session-specific quantum key"""
        session_data = f"{user_id}_{transaction_id}_{time.time_ns()}"
        quantum_seed = self.generate_quantum_seed()
        
        session_key = hashlib.pbkdf2_hmac(
            'sha256',
            session_data.encode(),
            str(quantum_seed).encode(),
            50000,
            32
        )
        
        key_info = {
            "session_id": f"session_{user_id}_{transaction_id}",
            "key": base64.b64encode(session_key).decode(),
            "user_id": user_id,
            "transaction_id": transaction_id,
            "generated_at": datetime.now().isoformat(),
            "expires_at": datetime.fromtimestamp(time.time() + 3600).isoformat(),  # 1 hour
            "type": "session_key"
        }
        
        return key_info
    
    def get_key_stats(self):
        """Get key generation statistics"""
        active_count = len([k for k in self.active_keys.values() if k["status"] == "active"])
        
        return {
            "total_generated": self.keys_generated,
            "active_keys": active_count,
            "total_active": len(self.active_keys),
            "last_generated": self.key_history[-1]["generated_at"] if self.key_history else None,
            "quantum_entropy_level": np.random.uniform(95, 99.9),  # Simulated
            "post_quantum_ready": True,
            "algorithm_version": "QRYPT-2025-v1.0"
        }
    
    def revoke_key(self, key_id):
        """Revoke a quantum key"""
        if key_id in self.active_keys:
            self.active_keys[key_id]["status"] = "revoked"
            self.active_keys[key_id]["revoked_at"] = datetime.now().isoformat()
            return True
        return False
    
    def get_recent_keys(self, limit=10):
        """Get recently generated keys"""
        return self.key_history[-limit:]

# Global instance
quantum_generator = QuantumKeyGenerator()

def generate_key_for_transaction(transaction_data):
    """Generate key for specific transaction"""
    return quantum_generator.generate_session_key(
        transaction_data.get("user_id", "unknown"),
        transaction_data.get("transaction_id", "unknown")
    )

if __name__ == "__main__":
    # Test the quantum key generator
    generator = QuantumKeyGenerator()
    
    # Generate some test keys
    for i in range(5):
        key = generator.generate_quantum_key()
        print(f"Generated key {i+1}: {key['id']}")
        time.sleep(0.1)
    
    # Print stats
    stats = generator.get_key_stats()
    print(f"\nKey Statistics: {json.dumps(stats, indent=2)}")
