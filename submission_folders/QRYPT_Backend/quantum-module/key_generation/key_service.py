import asyncio
import websockets
import json
import time
from quantum_key_generator import quantum_generator

class QuantumKeyService:
    def __init__(self):
        self.connected_clients = set()
        self.is_running = False
        
    async def register_client(self, websocket):
        """Register a new client"""
        self.connected_clients.add(websocket)
        print(f"Client connected. Total clients: {len(self.connected_clients)}")
        
    async def unregister_client(self, websocket):
        """Unregister a client"""
        self.connected_clients.discard(websocket)
        print(f"Client disconnected. Total clients: {len(self.connected_clients)}")
        
    async def broadcast_key_generation(self, key_info):
        """Broadcast new key generation to all clients"""
        if self.connected_clients:
            message = {
                "type": "new_key",
                "data": key_info,
                "timestamp": time.time()
            }
            
            disconnected = set()
            for client in self.connected_clients:
                try:
                    await client.send(json.dumps(message))
                except websockets.exceptions.ConnectionClosed:
                    disconnected.add(client)
                    
            # Remove disconnected clients
            for client in disconnected:
                self.connected_clients.discard(client)
    
    async def handle_client(self, websocket, path):
        """Handle individual client connections"""
        await self.register_client(websocket)
        try:
            # Send initial stats
            stats = quantum_generator.get_key_stats()
            await websocket.send(json.dumps({
                "type": "stats",
                "data": stats,
                "timestamp": time.time()
            }))
            
            # Send recent keys
            recent_keys = quantum_generator.get_recent_keys()
            await websocket.send(json.dumps({
                "type": "recent_keys",
                "data": recent_keys,
                "timestamp": time.time()
            }))
            
            # Keep connection alive and handle messages
            async for message in websocket:
                data = json.loads(message)
                
                if data.get("type") == "generate_key":
                    # Generate new key
                    key_info = quantum_generator.generate_quantum_key()
                    await self.broadcast_key_generation(key_info)
                    
                elif data.get("type") == "get_stats":
                    # Send current stats
                    stats = quantum_generator.get_key_stats()
                    await websocket.send(json.dumps({
                        "type": "stats",
                        "data": stats,
                        "timestamp": time.time()
                    }))
                    
        except websockets.exceptions.ConnectionClosed:
            pass
        finally:
            await self.unregister_client(websocket)
    
    async def auto_generate_keys(self):
        """Automatically generate keys at intervals"""
        while self.is_running:
            try:
                # Generate a new key every 10-30 seconds
                await asyncio.sleep(10 + (time.time() % 20))
                
                key_info = quantum_generator.generate_quantum_key()
                await self.broadcast_key_generation(key_info)
                
                # Broadcast updated stats
                stats = quantum_generator.get_key_stats()
                if self.connected_clients:
                    message = {
                        "type": "stats",
                        "data": stats,
                        "timestamp": time.time()
                    }
                    
                    disconnected = set()
                    for client in self.connected_clients:
                        try:
                            await client.send(json.dumps(message))
                        except websockets.exceptions.ConnectionClosed:
                            disconnected.add(client)
                            
                    for client in disconnected:
                        self.connected_clients.discard(client)
                        
            except Exception as e:
                print(f"Error in auto key generation: {e}")
                await asyncio.sleep(5)
    
    async def start_server(self, host="localhost", port=8765):
        """Start the WebSocket server"""
        self.is_running = True
        
        # Start auto key generation
        asyncio.create_task(self.auto_generate_keys())
        
        print(f"Starting Quantum Key Service on ws://{host}:{port}")
        
        # Start WebSocket server
        async with websockets.serve(self.handle_client, host, port):
            print("Quantum Key Service is running...")
            await asyncio.Future()  # Run forever

if __name__ == "__main__":
    service = QuantumKeyService()
    asyncio.run(service.start_server())
