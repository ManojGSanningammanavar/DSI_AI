#!/bin/bash

# Campus NeuroTwin Deployment Script
# Run this script to deploy the complete system

set -e

echo "🧠 Campus NeuroTwin - AI-First Campus Digitization"
echo "================================================"
echo

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

# Check if Docker Compose is available
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose and try again."
    exit 1
fi

echo "✅ Docker environment verified"
echo

# Navigate to deployment directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
cd "$SCRIPT_DIR"

echo "🏗️  Building and starting services..."
echo

# Stop any existing containers
docker-compose down

# Build and start services
docker-compose up --build -d

echo
echo "⏳ Waiting for services to be ready..."
echo

# Wait for backend health check
echo "🔍 Checking backend service..."
timeout=60
counter=0

while [ $counter -lt $timeout ]; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ Backend service is ready"
        break
    fi
    
    counter=$((counter + 1))
    sleep 1
    
    if [ $counter -eq $timeout ]; then
        echo "❌ Backend service failed to start within $timeout seconds"
        echo "📋 Check logs with: docker-compose logs backend"
        exit 1
    fi
done

# Wait a bit more for frontend
echo "🔍 Checking frontend service..."
sleep 5

if curl -f http://localhost:3000 > /dev/null 2>&1; then
    echo "✅ Frontend service is ready"
else
    echo "⚠️  Frontend may still be starting up"
fi

echo
echo "🎉 Campus NeuroTwin deployed successfully!"
echo
echo "🔗 Access your application:"
echo "   🖥️  Frontend Dashboard: http://localhost:3000"
echo "   🔧 Backend API: http://localhost:8000"
echo "   📖 API Documentation: http://localhost:8000/docs"
echo

echo "📋 Service Status:"
docker-compose ps

echo
echo "💡 Useful commands:"
echo "   📊 View logs: docker-compose logs -f [service_name]"
echo "   🔄 Restart: docker-compose restart [service_name]"
echo "   🛑 Stop all: docker-compose down"
echo "   📈 Monitor: docker-compose logs -f"

echo
echo "🚀 Ready for hackathon demo!"

# Optional: Open browser
if command -v open &> /dev/null; then
    echo "🌐 Opening dashboard in browser..."
    sleep 2
    open http://localhost:3000
elif command -v xdg-open &> /dev/null; then
    echo "🌐 Opening dashboard in browser..."
    sleep 2
    xdg-open http://localhost:3000
fi
