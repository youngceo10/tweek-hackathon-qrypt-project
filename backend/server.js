/**
 * QRYPT Backend Server - Node.js API
 * 
 * Main API server providing RESTful endpoints for the QRYPT fintech platform.
 * Features:
 * - Real-time transaction processing
 * - WebSocket communication for live updates
 * - Ghana mobile money simulation
 * - Fraud detection integration
 * - Rate limiting and security middleware
 * 
 * @author QRYPT Development Team
 * @version 1.0.0
 */

const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');
const rateLimit = require('express-rate-limit');
const http = require('http');
const WebSocket = require('ws');
require('dotenv').config();

// Import simulation service for real-time transaction generation
const simulationService = require('./simulation/realtimeService');

// Initialize Express application and HTTP server
const app = express();
const server = http.createServer(app);
const wss = new WebSocket.Server({ server });

const PORT = process.env.PORT || 3001;

// Security middleware configuration
app.use(helmet()); // Security headers
app.use(cors({
  origin: '*', // Allow all origins for demo purposes
  credentials: true
}));
app.use(morgan('combined')); // Request logging
app.use(express.json({ limit: '10mb' })); // JSON body parser
app.use(express.urlencoded({ extended: true })); // URL-encoded parser

// Rate limiting to prevent API abuse
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100 // limit each IP to 100 requests per windowMs
});
app.use('/api/', limiter);

// WebSocket connection handling
wss.on('connection', (ws) => {
  console.log('📱 New WebSocket client connected');
  simulationService.addClient(ws);
  
  ws.on('close', () => {
    console.log('📱 WebSocket client disconnected');
    simulationService.removeClient(ws);
  });
  
  ws.on('message', (message) => {
    try {
      const data = JSON.parse(message);
      if (data.type === 'subscribe') {
        ws.send(JSON.stringify({
          type: 'subscribed',
          message: 'Successfully subscribed to real-time updates'
        }));
      }
    } catch (error) {
      console.error('WebSocket message error:', error);
    }
  });
});

// Start simulation service
simulationService.start();

// Routes
app.get('/health', (req, res) => {
  res.status(200).json({ 
    status: 'OK', 
    timestamp: new Date().toISOString(),
  service: 'QRYPT Backend',
    simulation_running: simulationService.isRunning,
    version: '1.0.0'
  });
});

app.use('/api/auth', require('./api/auth'));
app.use('/api/payments', require('./api/payments'));
app.use('/api/transactions', require('./api/payments')); // Use payments router for transactions
app.use('/api/fraud', require('./api/fraud'));

// Simulation API routes
app.get('/api/simulation/status', (req, res) => {
  res.json({
    running: simulationService.isRunning,
    stats: simulationService.getStatistics()
  });
});

app.post('/api/simulation/start', (req, res) => {
  simulationService.start();
  res.json({ message: 'Simulation started', status: 'running' });
});

app.post('/api/simulation/stop', (req, res) => {
  simulationService.stop();
  res.json({ message: 'Simulation stopped', status: 'stopped' });
});

app.post('/api/simulation/stress-test', (req, res) => {
  const duration = req.body.duration || 30000;
  simulationService.simulateStressTest(duration);
  res.json({ message: 'Stress test started', duration });
});

app.get('/api/simulation/metrics', (req, res) => {
  const metrics = simulationService.generateSystemMetrics();
  res.json(metrics);
});

app.get('/api/simulation/fraud-alerts', (req, res) => {
  const threshold = parseFloat(req.query.threshold) || 0.7;
  const alerts = simulationService.getFraudAlerts(threshold);
  res.json(alerts);
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ 
    error: 'Something went wrong!',
    message: process.env.NODE_ENV === 'development' ? err.message : 'Internal server error'
  });
});

// 404 handler
app.use('*', (req, res) => {
  res.status(404).json({ error: 'Route not found' });
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`🚀 QRYPT Backend running on port ${PORT}`);
  console.log(`📊 Health check: http://localhost:${PORT}/health`);
  console.log(`📱 Mobile access: http://192.168.1.123:${PORT}/health`);
  console.log(`🔌 WebSocket server running on ws://localhost:${PORT}`);
  console.log(`🇬🇭 Ghana e-payment simulation active`);
});
