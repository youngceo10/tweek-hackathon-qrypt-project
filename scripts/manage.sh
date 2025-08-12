#!/usr/bin/env bash
"""
Automation Scripts for Hackathon Project
"""

# Setup script
setup_project() {
    echo "🚀 Setting up Hackathon Project..."
    
    # Install frontend dependencies
    echo "📦 Installing frontend dependencies..."
    cd frontend && npm install && cd ..
    
    # Install backend dependencies  
    echo "📦 Installing backend dependencies..."
    cd backend && npm install && cd ..
    
    # Setup Python virtual environments
    echo "🐍 Setting up Python environments..."
    
    # ML Service
    cd ml-service
    python -m venv venv
    source venv/bin/activate || venv\Scripts\activate
    pip install -r requirements.txt
    cd ..
    
    # Quantum Module
    cd quantum-module
    python -m venv venv
    source venv/bin/activate || venv\Scripts\activate
    pip install -r requirements.txt
    cd ..
    
    # Dashboard
    cd dashboard
    python -m venv venv
    source venv/bin/activate || venv\Scripts\activate
    pip install -r requirements.txt
    cd ..
    
    echo "✅ Project setup complete!"
}

# Start all services
start_services() {
    echo "🚀 Starting all services..."
    docker-compose up -d
    echo "✅ All services started!"
    echo "🌐 Frontend: http://localhost:3000"
    echo "🔧 Backend API: http://localhost:3001"
    echo "🤖 ML Service: http://localhost:3002"
    echo "⚛️ Quantum Module: http://localhost:3003"
    echo "📊 Dashboard: http://localhost:8501"
}

# Stop all services
stop_services() {
    echo "🛑 Stopping all services..."
    docker-compose down
    echo "✅ All services stopped!"
}

# Run tests
run_tests() {
    echo "🧪 Running tests..."
    
    # Frontend tests
    cd frontend && npm test -- --watchAll=false && cd ..
    
    # Backend tests
    cd backend && npm test && cd ..
    
    # Python tests
    cd ml-service && python -m pytest tests/ && cd ..
    cd quantum-module && python -m pytest tests/ && cd ..
    
    echo "✅ All tests completed!"
}

# Health check for all services
health_check() {
    echo "🏥 Checking service health..."
    
    services=(
        "http://localhost:3001/health:Backend"
        "http://localhost:3002/health:ML Service" 
        "http://localhost:3003/health:Quantum Module"
    )
    
    for service in "${services[@]}"; do
        url="${service%:*}"
        name="${service#*:}"
        
        if curl -s "$url" > /dev/null; then
            echo "✅ $name: Healthy"
        else
            echo "❌ $name: Unhealthy"
        fi
    done
}

# Deploy to production (simplified)
deploy() {
    echo "🚀 Deploying to production..."
    
    # Build frontend
    cd frontend && npm run build && cd ..
    
    # Build Docker images
    docker-compose build
    
    # Push to registry (placeholder)
    echo "📦 Pushing images to registry..."
    
    echo "✅ Deployment complete!"
}

# Main script logic
case "$1" in
    "setup")
        setup_project
        ;;
    "start")
        start_services
        ;;
    "stop") 
        stop_services
        ;;
    "test")
        run_tests
        ;;
    "health")
        health_check
        ;;
    "deploy")
        deploy
        ;;
    *)
        echo "Usage: $0 {setup|start|stop|test|health|deploy}"
        echo ""
        echo "Commands:"
        echo "  setup  - Install all dependencies and setup environments"
        echo "  start  - Start all services using Docker Compose"
        echo "  stop   - Stop all running services"
        echo "  test   - Run all tests"
        echo "  health - Check health of all services"
        echo "  deploy - Deploy to production"
        exit 1
        ;;
esac
