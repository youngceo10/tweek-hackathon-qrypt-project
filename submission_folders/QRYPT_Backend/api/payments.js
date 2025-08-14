const express = require('express');
const router = express.Router();
const simulationService = require('../simulation/realtimeService');

// Get recent transactions for Ghana dashboard
router.get('/recent', async (req, res) => {
  try {
    const limit = parseInt(req.query.limit) || 100;
    const transactions = simulationService.getRecentTransactions(limit);
    res.status(200).json(transactions);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch recent transactions', details: error.message });
  }
});

// Get transactions by type
router.get('/type/:type', async (req, res) => {
  try {
    const { type } = req.params;
    const limit = parseInt(req.query.limit) || 50;
    const transactions = simulationService.getTransactionsByType(type, limit);
    res.status(200).json(transactions);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch transactions by type', details: error.message });
  }
});

// Get transactions by region
router.get('/region/:region', async (req, res) => {
  try {
    const { region } = req.params;
    const limit = parseInt(req.query.limit) || 50;
    const transactions = simulationService.getTransactionsByRegion(region, limit);
    res.status(200).json(transactions);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch transactions by region', details: error.message });
  }
});

// Get transaction by ID
router.get('/:id', async (req, res) => {
  try {
    const { id } = req.params;
    const transaction = simulationService.getTransactionById(id);
    
    if (!transaction) {
      return res.status(404).json({ error: 'Transaction not found' });
    }
    
    res.status(200).json(transaction);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch transaction', details: error.message });
  }
});

// Mock payment processing with realistic Ghana data
router.post('/process', async (req, res) => {
  try {
    const { amount, currency, method, recipient, note } = req.body;
    
    // Use the data generator to create a realistic transaction
    const generator = simulationService.generator;
    const sender = generator.generatePerson();
    const recipientPerson = typeof recipient === 'string' ? 
      { name: recipient, phone: recipient } : 
      generator.generatePerson();
    
    const transaction = {
      id: generator.generateTransactionId(method || 'Mobile Money'),
      timestamp: new Date().toISOString(),
      amount: parseFloat(amount),
      currency: currency || 'GHS',
      type: method || 'Mobile Money',
      status: 'processing',
      sender,
      recipient: recipientPerson,
      region: sender.region,
      international: false,
      quantum_secured: true,
      reference: `REF${Date.now()}${Math.floor(Math.random() * 1000)}`,
      description: note || generator.generateDescription(method || 'Mobile Money'),
      fees: generator.calculateFees(parseFloat(amount), method || 'Mobile Money'),
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString()
    };
    
    // Simulate fraud check
    transaction.fraud_score = generator.generateFraudScore(transaction);
    const isFraudulent = transaction.fraud_score > 0.8;
    
    if (isFraudulent) {
      transaction.status = 'blocked';
    } else {
      // Simulate processing delay
      setTimeout(() => {
        transaction.status = 'completed';
        transaction.updated_at = new Date().toISOString();
        
        // Add to transaction buffer
        simulationService.transactionBuffer.unshift(transaction);
        simulationService.updateStats([transaction]);
        simulationService.broadcastTransaction(transaction);
      }, 2000);
    }
    
    res.status(200).json({
      success: !isFraudulent,
      transaction,
      message: isFraudulent ? 
        'Transaction blocked due to fraud risk' : 
        'Payment is being processed'
    });
  } catch (error) {
    res.status(500).json({ error: 'Payment processing failed', details: error.message });
  }
});

// Get transaction history
router.get('/history', async (req, res) => {
  try {
    // Mock transaction history
    const transactions = [
      {
        id: 'txn_1',
        amount: 100.00,
        currency: 'USD',
        method: 'mobile_money',
        status: 'completed',
        timestamp: new Date(Date.now() - 86400000).toISOString()
      }
    ];
    
    res.status(200).json({ transactions });
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch transaction history' });
  }
});

module.exports = router;
