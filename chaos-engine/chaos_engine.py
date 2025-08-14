# Chaos Engineering Module
"""
Netflix-style Chaos Engineering for QRYPT Platform
Simulates server failures, network issues, and system resilience testing
"""

import random
import time
import threading
import logging
from datetime import datetime
from dataclasses import dataclass
from typing import List, Dict, Optional
import json

@dataclass
class ChaosEvent:
    """Represents a chaos engineering event"""
    event_id: str
    event_type: str
    target_service: str
    severity: str  # low, medium, high, critical
    description: str
    timestamp: datetime
    duration_seconds: int
    auto_recovery: bool
    status: str  # active, recovered, failed

class ChaosEngine:
    """Main chaos engineering orchestrator"""
    
    def __init__(self):
        self.active_events = []
        self.event_history = []
        self.is_running = False
        self.services = [
            "backend-api",
            "quantum-module", 
            "ml-service",
            "dashboard",
            "database",
            "load-balancer",
            "network-gateway"
        ]
        
        # Chaos profiles
        self.chaos_profiles = {
            "light": {"frequency": 300, "severity_weights": [0.7, 0.2, 0.1, 0.0]},  # Every 5 min
            "moderate": {"frequency": 180, "severity_weights": [0.5, 0.3, 0.15, 0.05]},  # Every 3 min
            "aggressive": {"frequency": 60, "severity_weights": [0.3, 0.4, 0.2, 0.1]},  # Every 1 min
            "extreme": {"frequency": 30, "severity_weights": [0.2, 0.3, 0.3, 0.2]}  # Every 30 sec
        }
        
        self.current_profile = "moderate"
        self.event_counter = 0
        
        # Setup logging
        self.logger = logging.getLogger("ChaosEngine")
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)
    
    def start_chaos_monkey(self):
        """Start the chaos monkey - begins random failure injection"""
        if self.is_running:
            return
        
        self.is_running = True
        self.logger.info("🐒 Chaos Monkey started - May the odds be ever in your favor!")
        
        # Start chaos thread
        chaos_thread = threading.Thread(target=self._chaos_worker, daemon=True)
        chaos_thread.start()
        
        # Start recovery thread
        recovery_thread = threading.Thread(target=self._recovery_worker, daemon=True)
        recovery_thread.start()
    
    def stop_chaos_monkey(self):
        """Stop the chaos monkey"""
        self.is_running = False
        self.logger.info("🐒 Chaos Monkey stopped - System at peace")
    
    def _chaos_worker(self):
        """Background worker that injects chaos events"""
        while self.is_running:
            try:
                profile = self.chaos_profiles[self.current_profile]
                frequency = profile["frequency"]
                
                # Wait for next chaos event
                time.sleep(frequency + random.uniform(-frequency*0.2, frequency*0.2))
                
                if self.is_running:
                    self._inject_chaos_event()
                    
            except Exception as e:
                self.logger.error(f"Chaos worker error: {e}")
                time.sleep(10)
    
    def _recovery_worker(self):
        """Background worker that handles auto-recovery"""
        while self.is_running:
            try:
                time.sleep(5)  # Check every 5 seconds
                
                current_time = datetime.now()
                
                for event in self.active_events[:]:  # Create copy to modify
                    if event.auto_recovery:
                        elapsed = (current_time - event.timestamp).total_seconds()
                        
                        if elapsed >= event.duration_seconds:
                            self._recover_from_event(event)
                            
            except Exception as e:
                self.logger.error(f"Recovery worker error: {e}")
                time.sleep(10)
    
    def _inject_chaos_event(self):
        """Inject a random chaos event"""
        self.event_counter += 1
        
        # Select severity based on profile
        profile = self.chaos_profiles[self.current_profile]
        severities = ["low", "medium", "high", "critical"]
        severity = random.choices(severities, weights=profile["severity_weights"])[0]
        
        # Select target service
        target_service = random.choice(self.services)
        
        # Generate event based on severity and service
        event = self._generate_chaos_event(severity, target_service)
        
        # Add to active events
        self.active_events.append(event)
        self.event_history.append(event)
        
        self.logger.warning(f"🌀 CHAOS INJECTED: {event.description}")
        
        return event
    
    def _generate_chaos_event(self, severity: str, target_service: str) -> ChaosEvent:
        """Generate specific chaos event based on severity and service"""
        
        event_templates = {
            "low": [
                "High CPU usage spike (80-90%)",
                "Temporary network latency increase (+100ms)",
                "Memory usage spike (70-85%)",
                "Disk I/O bottleneck",
                "Connection pool exhaustion (80%)"
            ],
            "medium": [
                "Service endpoint returning 5xx errors (50% requests)",
                "Database connection timeout",
                "API rate limiting activated",
                "Cache invalidation cascade",
                "Load balancer health check failures"
            ],
            "high": [
                "Service completely unavailable",
                "Database read replica failure",
                "Network partition between services",
                "Critical dependency service down",
                "Security certificate expired"
            ],
            "critical": [
                "Primary database server down",
                "Complete network outage",
                "All service instances crashed",
                "Data center power failure",
                "Critical security breach simulation"
            ]
        }
        
        duration_ranges = {
            "low": (10, 60),      # 10s - 1min
            "medium": (30, 180),  # 30s - 3min
            "high": (60, 300),    # 1min - 5min
            "critical": (120, 600) # 2min - 10min
        }
        
        auto_recovery_chances = {
            "low": 0.9,
            "medium": 0.8,
            "high": 0.6,
            "critical": 0.4
        }
        
        # Select random event template
        description = random.choice(event_templates[severity])
        duration = random.randint(*duration_ranges[severity])
        auto_recovery = random.random() < auto_recovery_chances[severity]
        
        return ChaosEvent(
            event_id=f"CHAOS{self.event_counter:04d}",
            event_type="failure_injection",
            target_service=target_service,
            severity=severity,
            description=f"{target_service}: {description}",
            timestamp=datetime.now(),
            duration_seconds=duration,
            auto_recovery=auto_recovery,
            status="active"
        )
    
    def _recover_from_event(self, event: ChaosEvent):
        """Recover from a chaos event"""
        event.status = "recovered"
        
        if event in self.active_events:
            self.active_events.remove(event)
        
        self.logger.info(f"✅ RECOVERED: {event.description}")
    
    def manual_chaos_injection(self, service: str, severity: str, description: str = None):
        """Manually inject a specific chaos event"""
        self.event_counter += 1
        
        if description is None:
            description = f"Manual chaos injection on {service}"
        
        duration_ranges = {
            "low": (10, 60),
            "medium": (30, 180),
            "high": (60, 300),
            "critical": (120, 600)
        }
        
        duration = random.randint(*duration_ranges.get(severity, (30, 120)))
        
        event = ChaosEvent(
            event_id=f"MANUAL{self.event_counter:04d}",
            event_type="manual_injection",
            target_service=service,
            severity=severity,
            description=f"{service}: {description}",
            timestamp=datetime.now(),
            duration_seconds=duration,
            auto_recovery=True,
            status="active"
        )
        
        self.active_events.append(event)
        self.event_history.append(event)
        
        self.logger.warning(f"🎯 MANUAL CHAOS: {event.description}")
        return event
    
    def set_chaos_profile(self, profile: str):
        """Change chaos engineering profile"""
        if profile in self.chaos_profiles:
            self.current_profile = profile
            self.logger.info(f"🔧 Chaos profile changed to: {profile}")
        else:
            raise ValueError(f"Unknown chaos profile: {profile}")
    
    def get_system_health(self) -> Dict:
        """Get current system health considering active chaos events"""
        total_events = len(self.active_events)
        
        if total_events == 0:
            health_score = 100
            status = "HEALTHY"
        else:
            # Calculate health degradation
            severity_impact = {
                "low": 5,
                "medium": 15,
                "high": 30,
                "critical": 50
            }
            
            impact = sum(severity_impact.get(event.severity, 10) for event in self.active_events)
            health_score = max(0, 100 - impact)
            
            if health_score >= 80:
                status = "DEGRADED"
            elif health_score >= 50:
                status = "UNSTABLE"
            else:
                status = "CRITICAL"
        
        # Service-specific health
        service_health = {}
        for service in self.services:
            service_events = [e for e in self.active_events if e.target_service == service]
            if not service_events:
                service_health[service] = "HEALTHY"
            else:
                worst_severity = max(e.severity for e in service_events)
                service_health[service] = "CRITICAL" if worst_severity == "critical" else "DEGRADED"
        
        return {
            "overall_health_score": health_score,
            "status": status,
            "active_chaos_events": total_events,
            "service_health": service_health,
            "chaos_profile": self.current_profile,
            "uptime_percentage": max(0, health_score),
            "last_update": datetime.now().isoformat()
        }
    
    def get_chaos_statistics(self) -> Dict:
        """Get chaos engineering statistics"""
        if not self.event_history:
            return {
                "total_events": 0,
                "events_by_severity": {},
                "events_by_service": {},
                "average_recovery_time": 0,
                "success_rate": 100
            }
        
        # Events by severity
        severity_count = {}
        for event in self.event_history:
            severity_count[event.severity] = severity_count.get(event.severity, 0) + 1
        
        # Events by service
        service_count = {}
        for event in self.event_history:
            service_count[event.target_service] = service_count.get(event.target_service, 0) + 1
        
        # Recovery statistics
        recovered_events = [e for e in self.event_history if e.status == "recovered"]
        if recovered_events:
            avg_recovery_time = sum(e.duration_seconds for e in recovered_events) / len(recovered_events)
            success_rate = (len(recovered_events) / len(self.event_history)) * 100
        else:
            avg_recovery_time = 0
            success_rate = 0
        
        return {
            "total_events": len(self.event_history),
            "events_by_severity": severity_count,
            "events_by_service": service_count,
            "average_recovery_time": avg_recovery_time,
            "success_rate": success_rate,
            "current_active_events": len(self.active_events)
        }
    
    def simulate_kofi_scenario(self):
        """Simulate the specific Kofi scenario - server failure during transaction"""
        self.logger.info("🎬 Starting Kofi Scenario Simulation...")
        
        # Inject server failure
        server_failure = self.manual_chaos_injection(
            service="backend-api",
            severity="high", 
            description="Server #3 Down - Auto-rerouting to Server #1"
        )
        
        # Simulate auto-rerouting (immediate recovery simulation)
        time.sleep(2)  # Brief outage
        
        # Mark as recovered with rerouting
        server_failure.description += " → Auto-rerouted successfully"
        self._recover_from_event(server_failure)
        
        self.logger.info("✅ Kofi Scenario Complete: Transaction rerouted without user impact")
        
        return {
            "scenario": "kofi_transaction_rerouting",
            "server_failure": server_failure.event_id,
            "recovery_time": "2 seconds",
            "user_impact": "None - seamless rerouting",
            "system_resilience": "EXCELLENT"
        }

# Global chaos engine instance
chaos_engine = ChaosEngine()

# Quick demo scenarios
def demo_light_chaos():
    """Demo: Light chaos for presentations"""
    chaos_engine.set_chaos_profile("light")
    chaos_engine.start_chaos_monkey()
    return "🐒 Light chaos mode activated - Perfect for demos"

def demo_kofi_scenario():
    """Demo: Kofi's transaction scenario"""
    return chaos_engine.simulate_kofi_scenario()

def demo_system_resilience():
    """Demo: Show system resilience under pressure"""
    chaos_engine.set_chaos_profile("moderate")
    
    # Inject multiple events
    events = []
    events.append(chaos_engine.manual_chaos_injection("ml-service", "medium", "High load - fraud detection slower"))
    events.append(chaos_engine.manual_chaos_injection("quantum-module", "low", "Increased key generation latency"))
    
    health = chaos_engine.get_system_health()
    
    return {
        "events_injected": len(events),
        "system_health": health,
        "message": "System remains operational despite multiple issues"
    }

if __name__ == "__main__":
    # Demo the chaos engine
    print("🌀 QRYPT Chaos Engineering Demo")
    print("=" * 50)
    
    # Start chaos monkey
    chaos_engine.start_chaos_monkey()
    
    # Run for 30 seconds
    time.sleep(30)
    
    # Show statistics
    stats = chaos_engine.get_chaos_statistics()
    health = chaos_engine.get_system_health()
    
    print(f"\nChaos Statistics: {stats}")
    print(f"System Health: {health}")
    
    # Demo Kofi scenario
    kofi_result = demo_kofi_scenario()
    print(f"\nKofi Scenario: {kofi_result}")
    
    # Stop chaos
    chaos_engine.stop_chaos_monkey()
