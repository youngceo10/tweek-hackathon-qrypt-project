const GhanaPaymentDataGenerator = require('./dataGenerator');
const EventEmitter = require('events');

class RealtimeSimulationService extends EventEmitter {
  constructor() {
    super();
    this.generator = new GhanaPaymentDataGenerator();
    this.isRunning = false;
    this.transactionBuffer = [];
    this.connectedClients = [];
    this.simulationStats = {
      totalTransactions: 0,
      totalVolume: 0,
      fraudDetected: 0,
      quantumSecured: 0,
      startTime: null
    };
  }

  start() {
    if (this.isRunning) return;
    
    this.isRunning = true;
    this.simulationStats.startTime = new Date();
    
    console.log('🚀 Starting Ghana e-payment real-time simulation...');
    
    // Generate initial batch of historical data
    this.generateHistoricalData();
    
    // Start real-time transaction generation
    this.startRealtimeGeneration();
    
    // Start system metrics simulation
    this.startSystemMetrics();
    
    this.emit('simulation-started');
  }

  stop() {
    this.isRunning = false;
    console.log('🛑 Stopping real-time simulation...');
    this.emit('simulation-stopped');
  }

  generateHistoricalData() {
    console.log('📊 Generating historical transaction data...');
    
    // Generate 1000 transactions over the last 30 days
    const historicalTransactions = this.generator.generateTransactionBatch(1000, 30);
    
    this.transactionBuffer = historicalTransactions;
    this.updateStats(historicalTransactions);
    
    console.log(`✅ Generated ${historicalTransactions.length} historical transactions`);
  }

  startRealtimeGeneration() {
    // Generate transactions at varying intervals (1-10 seconds)
    const generateTransaction = () => {
      if (!this.isRunning) return;
      
      const transaction = this.generator.generateRealtimeTransaction();
      this.transactionBuffer.unshift(transaction);
      
      // Keep only last 1000 transactions in memory
      if (this.transactionBuffer.length > 1000) {
        this.transactionBuffer = this.transactionBuffer.slice(0, 1000);
      }
      
      this.updateStats([transaction]);
      this.broadcastTransaction(transaction);
      
      // Variable interval based on time of day (simulate Ghana business hours)
      const now = new Date();
      const hour = now.getHours();
      let interval = 5000; // Default 5 seconds
      
      if (hour >= 8 && hour <= 18) {
        // Business hours - more frequent transactions
        interval = Math.random() * 3000 + 1000; // 1-4 seconds
      } else if (hour >= 19 && hour <= 22) {
        // Evening hours - moderate activity
        interval = Math.random() * 5000 + 2000; // 2-7 seconds
      } else {
        // Night hours - less activity
        interval = Math.random() * 10000 + 5000; // 5-15 seconds
      }
      
      setTimeout(generateTransaction, interval);
    };
    
    generateTransaction();
  }

  startSystemMetrics() {
    const updateMetrics = () => {
      if (!this.isRunning) return;
      
      const metrics = this.generateSystemMetrics();
      this.broadcastMetrics(metrics);
      
      setTimeout(updateMetrics, 5000); // Update every 5 seconds
    };
    
    updateMetrics();
  }

  generateSystemMetrics() {
    const now = new Date();
    const hour = now.getHours();
    
    // Simulate system load based on time of day
    let baseLoad = 30;
    if (hour >= 8 && hour <= 18) baseLoad = 65;
    else if (hour >= 19 && hour <= 22) baseLoad = 45;
    
    const load = Math.min(100, baseLoad + Math.random() * 20 - 10);
    
    return {
      timestamp: now.toISOString(),
      system: {
        cpu_usage: Math.round(load + Math.random() * 10 - 5),
        memory_usage: Math.round(60 + Math.random() * 20),
        disk_usage: Math.round(45 + Math.random() * 5),
        network_in: Math.round(Math.random() * 1000 + 100), // KB/s
        network_out: Math.round(Math.random() * 800 + 80)
      },
      performance: {
        avg_response_time: Math.round(50 + load * 0.5 + Math.random() * 20),
        transactions_per_second: Math.round(20 + (100 - load) * 0.3 + Math.random() * 10),
        success_rate: Math.max(95, 100 - load * 0.1 - Math.random() * 2),
        uptime: this.calculateUptime()
      },
      quantum: {
        key_generation_rate: Math.round(1800 + Math.random() * 400),
        encryption_success_rate: Math.max(99.8, 100 - Math.random() * 0.3),
        quantum_advantage: Math.round(87 + Math.random() * 10),
        keys_in_pool: Math.round(10000 + Math.random() * 5000)
      },
      fraud: {
        active_models: 12,
        detection_accuracy: Math.max(94, 98 - Math.random() * 2),
        false_positive_rate: Math.max(0.5, 2 - Math.random() * 1),
        processing_time: Math.round(15 + Math.random() * 10)
      }
    };
  }

  calculateUptime() {
    if (!this.simulationStats.startTime) return 0;
    
    const uptimeMs = Date.now() - this.simulationStats.startTime.getTime();
    const uptimeHours = uptimeMs / (1000 * 60 * 60);
    
    return Math.min(99.99, 99.5 + Math.random() * 0.4);
  }

  updateStats(transactions) {
    for (const transaction of transactions) {
      this.simulationStats.totalTransactions++;
      this.simulationStats.totalVolume += transaction.amount;
      
      if (transaction.fraud_score > 0.7) {
        this.simulationStats.fraudDetected++;
      }
      
      if (transaction.quantum_secured) {
        this.simulationStats.quantumSecured++;
      }
    }
  }

  broadcastTransaction(transaction) {
    this.emit('new-transaction', transaction);
    
    // Broadcast to connected clients (WebSocket simulation)
    this.connectedClients.forEach(client => {
      if (client.send) {
        client.send(JSON.stringify({
          type: 'transaction',
          data: transaction
        }));
      }
    });
  }

  broadcastMetrics(metrics) {
    this.emit('metrics-update', metrics);
    
    this.connectedClients.forEach(client => {
      if (client.send) {
        client.send(JSON.stringify({
          type: 'metrics',
          data: metrics
        }));
      }
    });
  }

  // API methods
  getRecentTransactions(limit = 50) {
    return this.transactionBuffer.slice(0, limit);
  }

  getTransactionById(id) {
    return this.transactionBuffer.find(t => t.id === id);
  }

  getTransactionsByType(type, limit = 20) {
    return this.transactionBuffer
      .filter(t => t.type === type)
      .slice(0, limit);
  }

  getTransactionsByRegion(region, limit = 20) {
    return this.transactionBuffer
      .filter(t => t.region === region)
      .slice(0, limit);
  }

  getFraudAlerts(threshold = 0.7) {
    return this.transactionBuffer
      .filter(t => t.fraud_score > threshold)
      .slice(0, 20);
  }

  getStatistics() {
    const recentTransactions = this.transactionBuffer.slice(0, 100);
    const last24h = this.transactionBuffer.filter(t => 
      new Date(t.timestamp) > new Date(Date.now() - 24 * 60 * 60 * 1000)
    );
    
    return {
      ...this.simulationStats,
      recent: {
        total_transactions: recentTransactions.length,
        total_volume: recentTransactions.reduce((sum, t) => sum + t.amount, 0),
        avg_amount: recentTransactions.length > 0 ? 
          recentTransactions.reduce((sum, t) => sum + t.amount, 0) / recentTransactions.length : 0,
        fraud_rate: recentTransactions.length > 0 ?
          recentTransactions.filter(t => t.fraud_score > 0.7).length / recentTransactions.length * 100 : 0,
        quantum_rate: recentTransactions.length > 0 ?
          recentTransactions.filter(t => t.quantum_secured).length / recentTransactions.length * 100 : 0
      },
      last24h: {
        transaction_count: last24h.length,
        volume: last24h.reduce((sum, t) => sum + t.amount, 0),
        by_region: this.groupByRegion(last24h),
        by_type: this.groupByType(last24h)
      }
    };
  }

  groupByRegion(transactions) {
    return transactions.reduce((acc, t) => {
      acc[t.region] = (acc[t.region] || 0) + 1;
      return acc;
    }, {});
  }

  groupByType(transactions) {
    return transactions.reduce((acc, t) => {
      acc[t.type] = (acc[t.type] || 0) + 1;
      return acc;
    }, {});
  }

  // Simulate stress testing
  simulateStressTest(duration = 30000) {
    console.log('🔥 Starting stress test simulation...');
    
    const originalInterval = 1000;
    const stressInterval = 100; // 10x more frequent
    
    const stressGeneration = () => {
      if (!this.isRunning) return;
      
      const transaction = this.generator.generateRealtimeTransaction();
      this.transactionBuffer.unshift(transaction);
      this.updateStats([transaction]);
      this.broadcastTransaction(transaction);
      
      setTimeout(stressGeneration, stressInterval);
    };
    
    // Start stress generation
    for (let i = 0; i < 10; i++) {
      setTimeout(stressGeneration, i * 50);
    }
    
    // Return to normal after duration
    setTimeout(() => {
      console.log('✅ Stress test completed');
      this.emit('stress-test-completed');
    }, duration);
  }

  addClient(client) {
    this.connectedClients.push(client);
  }

  removeClient(client) {
    const index = this.connectedClients.indexOf(client);
    if (index > -1) {
      this.connectedClients.splice(index, 1);
    }
  }
}

// Singleton instance
const simulationService = new RealtimeSimulationService();

module.exports = simulationService;
