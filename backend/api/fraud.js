const express = require('express');
const router = express.Router();

// Mock fraud detection data
let fraudAlerts = [];
let fraudRules = [
  { id: 1, name: 'High Amount', condition: 'amount > 10000', enabled: true, riskScore: 0.8 },
  { id: 2, name: 'Frequent Transactions', condition: 'transaction_count > 5 in 1 hour', enabled: true, riskScore: 0.6 },
  { id: 3, name: 'New Merchant', condition: 'merchant_age < 30 days', enabled: true, riskScore: 0.3 },
  { id: 4, name: 'International Transaction', condition: 'country != home_country', enabled: true, riskScore: 0.4 }
];

// Get fraud analytics
router.get('/analytics', (req, res) => {
  try {
    const now = new Date();
    const last24Hours = new Date(now.getTime() - 24 * 60 * 60 * 1000);
    const last7Days = new Date(now.getTime() - 7 * 24 * 60 * 60 * 1000);

    // Mock analytics data
    const analytics = {
      overview: {
        totalAlerts: fraudAlerts.length,
        alertsLast24h: fraudAlerts.filter(alert => new Date(alert.timestamp) > last24Hours).length,
        alertsLast7days: fraudAlerts.filter(alert => new Date(alert.timestamp) > last7Days).length,
        averageRiskScore: fraudAlerts.length > 0 
          ? fraudAlerts.reduce((sum, alert) => sum + alert.riskScore, 0) / fraudAlerts.length 
          : 0
      },
      riskDistribution: {
        low: fraudAlerts.filter(alert => alert.riskScore < 0.3).length,
        medium: fraudAlerts.filter(alert => alert.riskScore >= 0.3 && alert.riskScore < 0.7).length,
        high: fraudAlerts.filter(alert => alert.riskScore >= 0.7).length
      },
      topFraudTypes: [
        { type: 'High Amount', count: Math.floor(Math.random() * 50) + 10 },
        { type: 'Frequent Transactions', count: Math.floor(Math.random() * 40) + 5 },
        { type: 'Suspicious Location', count: Math.floor(Math.random() * 30) + 3 },
        { type: 'Card Testing', count: Math.floor(Math.random() * 20) + 1 }
      ],
      dailyTrends: generateDailyTrends(7)
    };

    res.json(analytics);
  } catch (error) {
    console.error('Fraud analytics error:', error);
    res.status(500).json({ message: 'Failed to retrieve fraud analytics' });
  }
});

// Get fraud alerts
router.get('/alerts', (req, res) => {
  try {
    const { status, limit = 20, offset = 0 } = req.query;
    
    let filteredAlerts = fraudAlerts;
    if (status) {
      filteredAlerts = fraudAlerts.filter(alert => alert.status === status);
    }

    const paginatedAlerts = filteredAlerts
      .slice(parseInt(offset), parseInt(offset) + parseInt(limit))
      .sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));

    res.json({
      alerts: paginatedAlerts,
      total: filteredAlerts.length,
      limit: parseInt(limit),
      offset: parseInt(offset)
    });
  } catch (error) {
    console.error('Fraud alerts error:', error);
    res.status(500).json({ message: 'Failed to retrieve fraud alerts' });
  }
});

// Create fraud alert
router.post('/alerts', (req, res) => {
  try {
    const { paymentId, riskScore, reason, details } = req.body;
    
    const alert = {
      id: fraudAlerts.length + 1,
      paymentId,
      riskScore: parseFloat(riskScore),
      reason,
      details: details || {},
      status: 'pending',
      timestamp: new Date(),
      investigatedBy: null,
      resolution: null
    };

    fraudAlerts.push(alert);

    res.status(201).json({
      message: 'Fraud alert created successfully',
      alert
    });
  } catch (error) {
    console.error('Create fraud alert error:', error);
    res.status(500).json({ message: 'Failed to create fraud alert' });
  }
});

// Update fraud alert status
router.put('/alerts/:id', (req, res) => {
  try {
    const { status, investigatedBy, resolution } = req.body;
    const alertId = parseInt(req.params.id);
    
    const alertIndex = fraudAlerts.findIndex(alert => alert.id === alertId);
    if (alertIndex === -1) {
      return res.status(404).json({ message: 'Fraud alert not found' });
    }

    fraudAlerts[alertIndex] = {
      ...fraudAlerts[alertIndex],
      status,
      investigatedBy,
      resolution,
      updatedAt: new Date()
    };

    res.json({
      message: 'Fraud alert updated successfully',
      alert: fraudAlerts[alertIndex]
    });
  } catch (error) {
    console.error('Update fraud alert error:', error);
    res.status(500).json({ message: 'Failed to update fraud alert' });
  }
});

// Get fraud detection rules
router.get('/rules', (req, res) => {
  try {
    res.json({
      rules: fraudRules,
      total: fraudRules.length
    });
  } catch (error) {
    console.error('Fraud rules error:', error);
    res.status(500).json({ message: 'Failed to retrieve fraud rules' });
  }
});

// Update fraud detection rule
router.put('/rules/:id', (req, res) => {
  try {
    const { enabled, riskScore } = req.body;
    const ruleId = parseInt(req.params.id);
    
    const ruleIndex = fraudRules.findIndex(rule => rule.id === ruleId);
    if (ruleIndex === -1) {
      return res.status(404).json({ message: 'Fraud rule not found' });
    }

    if (enabled !== undefined) fraudRules[ruleIndex].enabled = enabled;
    if (riskScore !== undefined) fraudRules[ruleIndex].riskScore = parseFloat(riskScore);

    res.json({
      message: 'Fraud rule updated successfully',
      rule: fraudRules[ruleIndex]
    });
  } catch (error) {
    console.error('Update fraud rule error:', error);
    res.status(500).json({ message: 'Failed to update fraud rule' });
  }
});

// Fraud detection endpoint
router.post('/detect', (req, res) => {
  try {
    const { transactionData } = req.body;
    
    if (!transactionData) {
      return res.status(400).json({ message: 'Transaction data required' });
    }

    // Simplified fraud detection logic
    const riskScore = calculateFraudRisk(transactionData);
    const isFraudulent = riskScore > 0.7;
    
    const detectionResult = {
      riskScore,
      isFraudulent,
      confidence: Math.random() * 0.3 + 0.7, // 70-100% confidence
      triggeredRules: getTriggeredRules(transactionData, riskScore),
      recommendation: isFraudulent ? 'block' : 'allow',
      timestamp: new Date()
    };

    res.json(detectionResult);
  } catch (error) {
    console.error('Fraud detection error:', error);
    res.status(500).json({ message: 'Fraud detection failed' });
  }
});

// Helper functions
function calculateFraudRisk(transactionData) {
  let riskScore = 0;
  const { amount, merchantId, cardNumber, location } = transactionData;

  // Amount-based risk
  if (amount > 10000) riskScore += 0.4;
  else if (amount > 5000) riskScore += 0.2;
  else if (amount > 1000) riskScore += 0.1;

  // Add random factor for demonstration
  riskScore += Math.random() * 0.3;

  return Math.min(riskScore, 1.0);
}

function getTriggeredRules(transactionData, riskScore) {
  const triggered = [];
  
  if (transactionData.amount > 10000) {
    triggered.push({ ruleId: 1, ruleName: 'High Amount', severity: 'high' });
  }
  
  if (riskScore > 0.5) {
    triggered.push({ ruleId: 2, ruleName: 'Risk Score Threshold', severity: 'medium' });
  }

  return triggered;
}

function generateDailyTrends(days) {
  const trends = [];
  const now = new Date();
  
  for (let i = days - 1; i >= 0; i--) {
    const date = new Date(now.getTime() - i * 24 * 60 * 60 * 1000);
    trends.push({
      date: date.toISOString().split('T')[0],
      alerts: Math.floor(Math.random() * 20) + 5,
      blocked: Math.floor(Math.random() * 10) + 1,
      falsePositives: Math.floor(Math.random() * 3)
    });
  }
  
  return trends;
}

module.exports = router;
