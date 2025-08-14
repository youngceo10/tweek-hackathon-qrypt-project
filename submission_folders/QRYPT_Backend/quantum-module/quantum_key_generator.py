"""
Quantum Key Generator Module
Provides quantum-inspired cryptographic key generation for QRYPT platform
"""

import random
import hashlib
import time
from datetime import datetime
import secrets


class QuantumKeyGenerator:
    """
    Quantum-inspired key generator that simulates quantum randomness
    for cryptographic key generation in the QRYPT platform
    """
    
    def __init__(self):
        self.active = True
        self.entropy_pool = []
        self.generation_count = 0
        self.last_generation = None
        self._initialize_entropy_pool()
    
    def _initialize_entropy_pool(self):
        """Initialize the quantum entropy pool"""
        # Simulate quantum entropy sources
        for _ in range(100):
            quantum_seed = secrets.token_bytes(32)
            timestamp_entropy = str(time.time_ns()).encode()
            combined = hashlib.sha256(quantum_seed + timestamp_entropy).digest()
            self.entropy_pool.append(combined)
    
    def generate_key(self, length=256):
        """
        Generate a quantum-inspired cryptographic key
        
        Args:
            length (int): Key length in bits (default: 256)
            
        Returns:
            str: Hexadecimal representation of the generated key
        """
        self.generation_count += 1
        self.last_generation = datetime.now()
        
        # Use quantum-inspired randomness
        entropy_source = secrets.choice(self.entropy_pool)
        timestamp_salt = str(time.time_ns()).encode()
        generation_salt = str(self.generation_count).encode()
        
        # Combine entropy sources
        combined_entropy = entropy_source + timestamp_salt + generation_salt
        key_hash = hashlib.sha256(combined_entropy).digest()
        
        # Generate key of requested length
        key_bytes = length // 8
        if len(key_hash) < key_bytes:
            # Extend key using PBKDF2-like stretching
            extended_key = hashlib.pbkdf2_hmac('sha256', key_hash, timestamp_salt, 10000, key_bytes)
            return extended_key.hex()
        
        return key_hash[:key_bytes].hex()
    
    def generate_quantum_pair(self):
        """Generate a quantum-entangled key pair"""
        # Simulate quantum entanglement for key pairs
        shared_entropy = secrets.token_bytes(32)
        
        # Alice's key
        alice_key = hashlib.sha256(shared_entropy + b'alice').digest().hex()
        
        # Bob's key (quantum-correlated)
        bob_key = hashlib.sha256(shared_entropy + b'bob').digest().hex()
        
        return {
            'alice_key': alice_key,
            'bob_key': bob_key,
            'correlation_id': hashlib.md5(shared_entropy).hexdigest(),
            'generation_time': datetime.now().isoformat()
        }
    
    def get_status(self):
        """Get current quantum generator status"""
        return {
            'active': self.active,
            'entropy_level': 'high',
            'generation_count': self.generation_count,
            'last_generation': self.last_generation.isoformat() if self.last_generation else None,
            'entropy_pool_size': len(self.entropy_pool),
            'quantum_advantage': random.uniform(85, 95)  # Simulate quantum advantage percentage
        }
    
    def refresh_entropy(self):
        """Refresh the quantum entropy pool"""
        self._initialize_entropy_pool()
        return {'status': 'entropy_refreshed', 'pool_size': len(self.entropy_pool)}


# Initialize global quantum generator instance
quantum_generator = QuantumKeyGenerator()


def get_quantum_key(length=256):
    """Convenience function to get a quantum key"""
    return quantum_generator.generate_key(length)


def get_quantum_status():
    """Convenience function to get quantum generator status"""
    return quantum_generator.get_status()
