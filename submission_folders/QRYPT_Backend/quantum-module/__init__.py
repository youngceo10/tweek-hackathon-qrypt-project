# Quantum Module Package
"""
QRYPT Quantum Security Module
Provides quantum key generation and cryptographic services
"""

from .quantum_key_generator import QuantumKeyGenerator, get_quantum_key, get_quantum_status

__version__ = "1.0.0"
__all__ = ["QuantumKeyGenerator", "get_quantum_key", "get_quantum_status"]
