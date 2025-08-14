/**
 * QRYPT Real-Time Dashboard Component
 * Direct WebSocket connection to backend for live data
 */

import React, { useState, useEffect, useRef } from 'react';
import {
  Box,
  Grid,
  Card,
  CardContent,
  Typography,
  Chip,
  LinearProgress,
  Alert
} from '@mui/material';
import {
  AccountBalance,
  Security,
  TrendingUp,
  Warning
} from '@mui/icons-material';
import API_CONFIG from '../api/config';

const QryptRealTimeDashboard = () => {
  const [isConnected, setIsConnected] = useState(false);
  const [liveStats, setLiveStats] = useState({
    transactions: { total: 0, success_rate: 0 },
    fraud: { total_detected: 0, risk_score: 0 },
    quantum: { keys_generated: 0, entropy_level: 0 }
  });
  const [transactionHistory, setTransactionHistory] = useState([]);
  const [systemHealth, setSystemHealth] = useState({ status: 'checking' });
  const ws = useRef(null);

  useEffect(() => {
    // Connect to WebSocket
    const connectWS = () => {
      connectWebSocket();
    };
    
    connectWS();
    
    // Check system health
    checkSystemHealth();
    
    return () => {
      if (ws.current) {
        ws.current.close();
      }
    };
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  const connectWebSocket = () => {
    try {
      const wsUrl = API_CONFIG.BASE_URL.replace('http', 'ws') + '/socket.io/?transport=websocket';
      ws.current = new WebSocket(wsUrl);
      
      ws.current.onopen = () => {
        console.log('WebSocket connected to QRYPT backend');
        setIsConnected(true);
        
        // Subscribe to live updates
        ws.current.send(JSON.stringify({ type: 'subscribe_transactions' }));
        ws.current.send(JSON.stringify({ type: 'subscribe_quantum' }));
        ws.current.send(JSON.stringify({ type: 'get_live_stats' }));
      };
      
      ws.current.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          handleWebSocketMessage(data);
        } catch (error) {
          console.error('WebSocket message parse error:', error);
        }
      };
      
      ws.current.onclose = () => {
        console.log('WebSocket disconnected');
        setIsConnected(false);
        
        // Reconnect after 5 seconds
        setTimeout(connectWebSocket, 5000);
      };
      
      ws.current.onerror = (error) => {
        console.error('WebSocket error:', error);
        setIsConnected(false);
      };
      
    } catch (error) {
      console.error('WebSocket connection failed:', error);
      setIsConnected(false);
    }
  };

  const handleWebSocketMessage = (data) => {
    switch (data.type) {
      case 'transaction_update':
        handleTransactionUpdate(data.data);
        break;
      case 'live_stats':
        setLiveStats(data.data || liveStats);
        break;
      case 'quantum_update':
        handleQuantumUpdate(data.data);
        break;
      default:
        console.log('Unknown WebSocket message:', data);
    }
  };

  const handleTransactionUpdate = (transaction) => {
    setTransactionHistory(prev => {
      const newHistory = [transaction, ...prev].slice(0, 50); // Keep last 50
      return newHistory;
    });
  };

  const handleQuantumUpdate = (quantumData) => {
    setLiveStats(prev => ({
      ...prev,
      quantum: { ...prev.quantum, ...quantumData }
    }));
  };

  const checkSystemHealth = async () => {
    try {
      const response = await fetch(`${API_CONFIG.BASE_URL}/api/health`);
      const health = await response.json();
      setSystemHealth(health);
    } catch (error) {
      setSystemHealth({ status: 'error', message: 'Backend unavailable' });
    }
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD'
    }).format(amount || 0);
  };

  return (
    <Box sx={{ p: 3 }}>
      {/* Connection Status */}
      <Alert 
        severity={isConnected ? 'success' : 'warning'} 
        sx={{ mb: 3 }}
        icon={isConnected ? <Security /> : <Warning />}
      >
        {isConnected ? 'Connected to QRYPT Backend' : 'Connecting to QRYPT Backend...'}
      </Alert>

      {/* Live Statistics */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" mb={2}>
                <AccountBalance color="primary" sx={{ mr: 1 }} />
                <Typography variant="h6">Transactions</Typography>
              </Box>
              <Typography variant="h4" color="primary">
                {liveStats.transactions?.total || 0}
              </Typography>
              <Typography variant="body2" color="textSecondary">
                Success Rate: {((liveStats.transactions?.success_rate || 0) * 100).toFixed(1)}%
              </Typography>
              <LinearProgress 
                variant="determinate" 
                value={(liveStats.transactions?.success_rate || 0) * 100} 
                sx={{ mt: 1 }}
              />
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" mb={2}>
                <Security color="error" sx={{ mr: 1 }} />
                <Typography variant="h6">Fraud Detection</Typography>
              </Box>
              <Typography variant="h4" color="error">
                {liveStats.fraud?.total_detected || 0}
              </Typography>
              <Typography variant="body2" color="textSecondary">
                Risk Score: {((liveStats.fraud?.risk_score || 0) * 100).toFixed(1)}%
              </Typography>
              <LinearProgress 
                variant="determinate" 
                value={(liveStats.fraud?.risk_score || 0) * 100} 
                color="error"
                sx={{ mt: 1 }}
              />
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" mb={2}>
                <TrendingUp color="secondary" sx={{ mr: 1 }} />
                <Typography variant="h6">Quantum Keys</Typography>
              </Box>
              <Typography variant="h4" color="secondary">
                {liveStats.quantum?.keys_generated || 0}
              </Typography>
              <Typography variant="body2" color="textSecondary">
                Entropy: {((liveStats.quantum?.entropy_level || 0) * 100).toFixed(1)}%
              </Typography>
              <LinearProgress 
                variant="determinate" 
                value={(liveStats.quantum?.entropy_level || 0) * 100} 
                color="secondary"
                sx={{ mt: 1 }}
              />
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Live Transaction Feed */}
      <Card>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            Live Transaction Feed
          </Typography>
          {transactionHistory.length > 0 ? (
            <Box sx={{ maxHeight: 400, overflow: 'auto' }}>
              {transactionHistory.slice(0, 10).map((transaction, index) => (
                <Box 
                  key={transaction.id || index} 
                  sx={{ 
                    p: 2, 
                    border: '1px solid #e0e0e0', 
                    borderRadius: 1, 
                    mb: 1,
                    backgroundColor: index === 0 ? '#f3e5f5' : 'white'
                  }}
                >
                  <Grid container spacing={2} alignItems="center">
                    <Grid item xs={12} sm={3}>
                      <Typography variant="body2" fontWeight="bold">
                        {transaction.id}
                      </Typography>
                    </Grid>
                    <Grid item xs={12} sm={2}>
                      <Typography variant="body2">
                        {formatCurrency(transaction.amount)}
                      </Typography>
                    </Grid>
                    <Grid item xs={12} sm={2}>
                      <Chip 
                        label={transaction.status || 'pending'} 
                        size="small" 
                        color={transaction.status === 'completed' ? 'success' : 'warning'}
                      />
                    </Grid>
                    <Grid item xs={12} sm={2}>
                      <Chip 
                        label={transaction.fraud_risk || 'low'} 
                        size="small" 
                        color={transaction.fraud_risk === 'high' ? 'error' : 'default'}
                      />
                    </Grid>
                    <Grid item xs={12} sm={3}>
                      <Typography variant="caption" color="textSecondary">
                        {new Date(transaction.timestamp).toLocaleTimeString()}
                      </Typography>
                    </Grid>
                  </Grid>
                </Box>
              ))}
            </Box>
          ) : (
            <Typography variant="body2" color="textSecondary">
              Waiting for live transactions...
            </Typography>
          )}
        </CardContent>
      </Card>

      {/* System Health */}
      <Card sx={{ mt: 3 }}>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            System Health
          </Typography>
          <Grid container spacing={2}>
            <Grid item xs={12} sm={6}>
              <Box display="flex" alignItems="center">
                <Typography variant="body2" sx={{ mr: 1 }}>Backend:</Typography>
                <Chip 
                  label={systemHealth.status} 
                  size="small"
                  color={systemHealth.status === 'healthy' ? 'success' : 'error'}
                />
              </Box>
            </Grid>
            <Grid item xs={12} sm={6}>
              <Box display="flex" alignItems="center">
                <Typography variant="body2" sx={{ mr: 1 }}>WebSocket:</Typography>
                <Chip 
                  label={isConnected ? 'Connected' : 'Disconnected'} 
                  size="small"
                  color={isConnected ? 'success' : 'error'}
                />
              </Box>
            </Grid>
          </Grid>
        </CardContent>
      </Card>
    </Box>
  );
};

export default QryptRealTimeDashboard;
