# Chaos Engineering Profiles
"""
Predefined chaos profiles for different testing scenarios
"""

from chaos_engine import chaos_engine, demo_kofi_scenario, demo_system_resilience

# Available chaos profiles
CHAOS_PROFILES = {
    "demo": {
        "name": "Demo Mode",
        "description": "Light chaos perfect for presentations",
        "frequency": 300,
        "severity_weights": [0.8, 0.15, 0.05, 0.0]
    },
    "development": {
        "name": "Development Testing", 
        "description": "Moderate chaos for development environments",
        "frequency": 180,
        "severity_weights": [0.6, 0.25, 0.10, 0.05]
    },
    "staging": {
        "name": "Staging Environment",
        "description": "Realistic chaos for staging tests",
        "frequency": 120,
        "severity_weights": [0.4, 0.35, 0.20, 0.05]
    },
    "production": {
        "name": "Production Resilience",
        "description": "Careful chaos for production testing",
        "frequency": 600,
        "severity_weights": [0.7, 0.20, 0.08, 0.02]
    }
}

# Demo scenarios
DEMO_SCENARIOS = {
    "kofi_transaction": {
        "name": "Kofi's Payment Scenario",
        "description": "Server failure during transaction with auto-rerouting",
        "function": demo_kofi_scenario
    },
    "system_resilience": {
        "name": "System Resilience Test",
        "description": "Multiple service degradation test",
        "function": demo_system_resilience
    }
}

def start_demo_mode():
    """Start chaos engine in demo mode"""
    chaos_engine.set_chaos_profile("light")
    chaos_engine.start_chaos_monkey()
    return "Demo chaos mode activated"

def run_kofi_demo():
    """Run the Kofi transaction demo"""
    return demo_kofi_scenario()

# Export for use in other modules
__all__ = ['CHAOS_PROFILES', 'DEMO_SCENARIOS', 'start_demo_mode', 'run_kofi_demo', 'chaos_engine']