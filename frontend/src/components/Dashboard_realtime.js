import React, { useState, useEffect } from 'react';
import {
  Container,
  Typography,
  Card,
  CardContent,
  Grid,
  Box,
  Button,
  Avatar,
  Chip,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Alert,
  AlertTitle,
  Switch,
  FormControlLabel,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions
} from '@mui/material';
import {
  CreditCard,
  PhoneAndroid,
  Visibility,
  VisibilityOff,
  Send,
  Add,
  Receipt,
  Security,
  Warning,
  CheckCircle,
  TrendingUp,
  AttachMoney,
  Shield,
  Speed
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const Dashboard = () => {
  const [showBalance, setShowBalance] = useState(true);
  const [liveMode, setLiveMode] = useState(false);
  const [lastAction, setLastAction] = useState('');
  const [fraudAlerts, setFraudAlerts] = useState([
    {
      id: 'FA001',
      type: 'Blocked Transaction',
      description: 'Large transfer amount detected',
      amount: 'GHS 8,500.00',
      timestamp: new Date(Date.now() - 5 * 60000),
      severity: 'high'
    },
    {
      id: 'FA002',
      type: 'Velocity Alert',
      description: 'Multiple rapid transactions',
      count: '5 transactions in 2 minutes',
      timestamp: new Date(Date.now() - 15 * 60000),
      severity: 'medium'
    }
  ]);
  
  const [recentTransactions, setRecentTransactions] = useState([
    {
      id: 'T001',
      description: 'Mobile Money Transfer',
      amount: -250.00,
      timestamp: new Date(Date.now() - 10 * 60000),
      status: 'Completed',
      flagged: false
    },
    {
      id: 'T002',
      description: 'Salary Deposit',
      amount: 3200.00,
      timestamp: new Date(Date.now() - 2 * 60 * 60000),
      status: 'Completed',
      flagged: false
    },
    {
      id: 'T003',
      description: 'Online Purchase',
      amount: -89.50,
      timestamp: new Date(Date.now() - 4 * 60 * 60000),
      status: 'Under Review',
      flagged: true
    }
  ]);
  
  const [showFraudDialog, setShowFraudDialog] = useState(false);
  const [selectedAlert, setSelectedAlert] = useState(null);

  // Real-time simulation functions
  const generateRandomTransaction = () => {
    const types = [
      { desc: 'Mobile Money Transfer', prob: 0.4, amount: [-500, -50] },
      { desc: 'Online Purchase', prob: 0.25, amount: [-200, -10] },
      { desc: 'ATM Withdrawal', prob: 0.2, amount: [-1000, -100] },
      { desc: 'Salary Deposit', prob: 0.08, amount: [2000, 5000] },
      { desc: 'Refund', prob: 0.05, amount: [50, 300] },
      { desc: 'Large Transfer', prob: 0.02, amount: [-5000, -1000] }
    ];
    
    const randomType = types[Math.floor(Math.random() * types.length)];
    const isFraud = Math.random() < 0.03;
    const amount = Math.random() * (randomType.amount[1] - randomType.amount[0]) + randomType.amount[0];
    
    return {
      id: `T${Date.now()}${Math.floor(Math.random() * 1000)}`,
      description: randomType.desc,
      amount: parseFloat(amount.toFixed(2)),
      timestamp: new Date(),
      status: isFraud ? 'Blocked' : Math.random() > 0.9 ? 'Under Review' : 'Completed',
      flagged: isFraud || Math.random() < 0.05
    };
  };

  const generateFraudAlert = () => {
    const fraudTypes = [
      'Suspicious Transaction Pattern',
      'Velocity Limit Exceeded',
      'Geographic Anomaly Detected',
      'Device Fingerprint Mismatch',
      'Large Amount Alert'
    ];
    
    return {
      id: `FA${Date.now()}`,
      type: 'Fraud Alert',
      description: fraudTypes[Math.floor(Math.random() * fraudTypes.length)],
      amount: `GHS ${(Math.random() * 10000 + 1000).toFixed(2)}`,
      timestamp: new Date(),
      severity: Math.random() > 0.5 ? 'high' : 'medium'
    };
  };

  // Real-time action handlers
  const handleQuickSendMoney = () => {
    const transaction = generateRandomTransaction();
    transaction.description = 'Quick Send Money';
    transaction.amount = -(Math.random() * 1000 + 50);
    setRecentTransactions(prev => [transaction, ...prev.slice(0, 9)]);
    setLastAction(`💸 Sent GHS ${Math.abs(transaction.amount).toFixed(2)} at ${new Date().toLocaleTimeString()}`);
  };

  const handleQuickTopUp = () => {
    const transaction = generateRandomTransaction();
    transaction.description = 'Mobile Money Top Up';
    transaction.amount = Math.random() * 500 + 100;
    setRecentTransactions(prev => [transaction, ...prev.slice(0, 9)]);
    setLastAction(`⬆️ Topped up GHS ${transaction.amount.toFixed(2)} at ${new Date().toLocaleTimeString()}`);
  };

  const handleQuickPayBills = () => {
    const transaction = generateRandomTransaction();
    transaction.description = 'Bill Payment';
    transaction.amount = -(Math.random() * 300 + 50);
    setRecentTransactions(prev => [transaction, ...prev.slice(0, 9)]);
    setLastAction(`🧾 Paid bill GHS ${Math.abs(transaction.amount).toFixed(2)} at ${new Date().toLocaleTimeString()}`);
  };

  const handleSimulateFraud = () => {
    const fraudAlert = generateFraudAlert();
    const fraudTransaction = generateRandomTransaction();
    fraudTransaction.status = 'Blocked';
    fraudTransaction.flagged = true;
    fraudTransaction.description = '🚨 Suspicious Activity Detected';
    
    setFraudAlerts(prev => [fraudAlert, ...prev.slice(0, 4)]);
    setRecentTransactions(prev => [fraudTransaction, ...prev.slice(0, 9)]);
    setLastAction(`🚨 Fraud detected and blocked at ${new Date().toLocaleTimeString()}`);
  };

  const toggleLiveMode = () => {
    setLiveMode(!liveMode);
    setLastAction(`🔄 Live mode ${!liveMode ? 'enabled' : 'disabled'} at ${new Date().toLocaleTimeString()}`);
  };

  // Auto-generate transactions when live mode is on
  useEffect(() => {
    let interval;
    if (liveMode) {
      interval = setInterval(() => {
        if (Math.random() < 0.3) {
          const transaction = generateRandomTransaction();
          setRecentTransactions(prev => [transaction, ...prev.slice(0, 9)]);
          
          if (transaction.flagged) {
            const fraudAlert = generateFraudAlert();
            setFraudAlerts(prev => [fraudAlert, ...prev.slice(0, 4)]);
          }
        }
      }, 3000);
    }
    return () => clearInterval(interval);
  }, [liveMode]);

  const user = {
    name: 'Kwame Asante',
    accountNumber: '****7891',
    balance: 5420.75
  };

  const linkedCards = [
    {
      id: 1,
      type: 'Visa',
      bank: 'GCB Bank',
      last4: '1047',
      balance: 2850.00,
      primary: true,
      color: '#1976d2'
    },
    {
      id: 2,
      type: 'MTN MoMo',
      bank: 'MTN Mobile Money',
      last4: '0123',
      balance: 1240.50,
      primary: false,
      color: '#ffd600'
    },
    {
      id: 3,
      type: 'Mastercard',
      bank: 'Ecobank',
      last4: '3456',
      balance: 890.25,
      primary: false,
      color: '#ff5722'
    },
    {
      id: 4,
      type: 'Vodafone Cash',
      bank: 'Vodafone Cash',
      last4: '7890',
      balance: 440.00,
      primary: false,
      color: '#e91e63'
    }
  ];

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-GH', {
      style: 'currency',
      currency: 'GHS',
      minimumFractionDigits: 2
    }).format(amount);
  };

  const formatTime = (date) => {
    return date.toLocaleTimeString('en-US', {
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const handleFraudAlertClick = (alert) => {
    setSelectedAlert(alert);
    setShowFraudDialog(true);
  };

  return (
    <Container maxWidth="xl" sx={{ py: 3 }}>
      {/* Add CSS for pulse animation */}
      <style>
        {`
          @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.7; }
            100% { opacity: 1; }
          }
        `}
      </style>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        {/* Header */}
        <Box display="flex" justifyContent="space-between" alignItems="center" mb={4}>
          <Box>
            <Typography variant="h4" fontWeight="bold" color="#006B3F">
              Welcome back, {user.name}! 🇬🇭
            </Typography>
            <Typography variant="subtitle1" color="text.secondary">
              Account: {user.accountNumber} | Secured by Quantum Encryption
            </Typography>
          </Box>
          <Box display="flex" alignItems="center" gap={2}>
            {liveMode && (
              <Chip 
                icon={<Speed />} 
                label="🔴 Live Mode Active" 
                color="success" 
                sx={{ animation: 'pulse 2s infinite' }}
              />
            )}
            <Chip 
              icon={<Shield />} 
              label="99.94% Fraud Protection Active" 
              color="success" 
              variant="outlined" 
            />
          </Box>
        </Box>

        {/* Real-time Status */}
        {liveMode && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            style={{ marginBottom: 16 }}
          >
            <Alert 
              severity="info" 
              sx={{ bgcolor: 'rgba(76, 175, 80, 0.1)', borderColor: 'success.main' }}
            >
              <AlertTitle>🔴 Live Transaction Monitoring</AlertTitle>
              Real-time fraud detection and transaction processing is active. 
              New transactions will appear automatically.
            </Alert>
          </motion.div>
        )}

        {/* Last Action Alert */}
        {lastAction && (
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            style={{ marginBottom: 16 }}
          >
            <Alert 
              severity="success"
              action={
                <Button 
                  color="inherit" 
                  size="small" 
                  onClick={() => setLastAction('')}
                >
                  Clear
                </Button>
              }
            >
              <AlertTitle>Latest Action</AlertTitle>
              {lastAction}
            </Alert>
          </motion.div>
        )}

        {/* Fraud Alerts */}
        {fraudAlerts.length > 0 && (
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            style={{ marginBottom: 24 }}
          >
            <Alert 
              severity="warning" 
              sx={{ mb: 2 }}
              action={
                <Box display="flex" alignItems="center" gap={1}>
                  {liveMode && (
                    <Chip 
                      label={`${fraudAlerts.length} Active`} 
                      size="small" 
                      color="warning"
                      sx={{ mr: 1 }}
                    />
                  )}
                  <Button color="inherit" size="small" onClick={() => setShowFraudDialog(true)}>
                    View All
                  </Button>
                </Box>
              }
            >
              <AlertTitle>🚨 Fraud Protection Active</AlertTitle>
              {fraudAlerts.length} security alert(s) detected. Your account is protected.
              {liveMode && fraudAlerts.length > 0 && (
                <Typography variant="caption" display="block" sx={{ mt: 0.5 }}>
                  Latest: {fraudAlerts[0].timestamp.toLocaleTimeString()}
                </Typography>
              )}
            </Alert>
          </motion.div>
        )}

        <Grid container spacing={3}>
          {/* Balance Card */}
          <Grid item xs={12} md={4}>
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.1 }}
            >
              <Card sx={{ 
                background: 'linear-gradient(135deg, #006B3F 0%, #FCD116 100%)',
                color: 'white',
                position: 'relative',
                overflow: 'hidden'
              }}>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="flex-start">
                    <Box>
                      <Typography variant="subtitle2" sx={{ opacity: 0.9 }}>
                        Available Balance
                      </Typography>
                      <Typography variant="h4" fontWeight="bold" sx={{ mt: 1 }}>
                        {showBalance ? formatCurrency(user.balance) : '••••••'}
                      </Typography>
                      <FormControlLabel
                        control={
                          <Switch
                            checked={showBalance}
                            onChange={(e) => setShowBalance(e.target.checked)}
                            size="small"
                            sx={{ color: 'white' }}
                          />
                        }
                        label={
                          <Box display="flex" alignItems="center" gap={1}>
                            {showBalance ? <Visibility fontSize="small" /> : <VisibilityOff fontSize="small" />}
                            <Typography variant="caption">
                              {showBalance ? 'Hide' : 'Show'}
                            </Typography>
                          </Box>
                        }
                        sx={{ mt: 2, '& .MuiFormControlLabel-label': { color: 'white', fontSize: '0.75rem' } }}
                      />
                    </Box>
                    <Avatar sx={{ bgcolor: 'rgba(255,255,255,0.2)', width: 56, height: 56 }}>
                      <AttachMoney fontSize="large" />
                    </Avatar>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>

          {/* Quick Actions */}
          <Grid item xs={12} md={8}>
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.2 }}
            >
              <Card>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                    <Typography variant="h6">
                      Quick Actions
                    </Typography>
                    <FormControlLabel
                      control={
                        <Switch
                          checked={liveMode}
                          onChange={toggleLiveMode}
                          color="success"
                        />
                      }
                      label={
                        <Box display="flex" alignItems="center" gap={1}>
                          <Speed fontSize="small" color={liveMode ? "success" : "disabled"} />
                          <Typography variant="caption" color={liveMode ? "success.main" : "text.disabled"}>
                            {liveMode ? 'Live Mode ON' : 'Live Mode OFF'}
                          </Typography>
                        </Box>
                      }
                    />
                  </Box>
                  
                  <Grid container spacing={2}>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="outlined"
                        startIcon={<Send />}
                        sx={{ py: 2 }}
                        onClick={handleQuickSendMoney}
                        color={liveMode ? "success" : "primary"}
                      >
                        Send Money
                      </Button>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="outlined"
                        startIcon={<Add />}
                        sx={{ py: 2 }}
                        onClick={handleQuickTopUp}
                        color={liveMode ? "success" : "primary"}
                      >
                        Top Up
                      </Button>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="outlined"
                        startIcon={<Receipt />}
                        sx={{ py: 2 }}
                        onClick={handleQuickPayBills}
                        color={liveMode ? "success" : "primary"}
                      >
                        Pay Bills
                      </Button>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="outlined"
                        startIcon={<Security />}
                        sx={{ py: 2 }}
                        onClick={handleSimulateFraud}
                        color="warning"
                      >
                        Test Fraud
                      </Button>
                    </Grid>
                  </Grid>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>

          {/* Linked Cards */}
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
            >
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Linked Accounts
                  </Typography>
                  <List>
                    {linkedCards.map((card) => (
                      <ListItem key={card.id} sx={{ px: 0 }}>
                        <ListItemIcon>
                          <Avatar sx={{ bgcolor: card.color, width: 40, height: 40 }}>
                            {card.type === 'MTN MoMo' || card.type === 'Vodafone Cash' ? <PhoneAndroid /> : <CreditCard />}
                          </Avatar>
                        </ListItemIcon>
                        <ListItemText
                          primary={
                            <Box display="flex" justifyContent="space-between" alignItems="center">
                              <Typography variant="subtitle2">
                                {card.bank} {card.type}
                                {card.primary && <Chip label="Primary" size="small" sx={{ ml: 1 }} />}
                              </Typography>
                              <Typography variant="subtitle2" fontWeight="bold">
                                {formatCurrency(card.balance)}
                              </Typography>
                            </Box>
                          }
                          secondary={`•••• •••• •••• ${card.last4}`}
                        />
                      </ListItem>
                    ))}
                  </List>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>

          {/* Transaction History */}
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.4 }}
            >
              <Card>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                    <Typography variant="h6">
                      Recent Transactions
                    </Typography>
                    {liveMode && (
                      <Chip 
                        icon={<Speed />}
                        label="Auto-updating"
                        size="small"
                        color="success"
                        variant="outlined"
                      />
                    )}
                  </Box>
                  <List>
                    {recentTransactions.map((transaction) => (
                      <ListItem key={transaction.id} sx={{ px: 0 }}>
                        <ListItemIcon>
                          <Avatar sx={{ 
                            bgcolor: transaction.amount > 0 ? '#4caf50' : transaction.flagged ? '#ff5722' : '#2196f3',
                            width: 40,
                            height: 40
                          }}>
                            {transaction.flagged ? <Warning /> :
                             transaction.amount > 0 ? <TrendingUp /> : <Send />}
                          </Avatar>
                        </ListItemIcon>
                        <ListItemText
                          primary={
                            <Box display="flex" justifyContent="space-between" alignItems="center">
                              <Typography variant="subtitle2">
                                {transaction.description}
                                {transaction.flagged && (
                                  <Chip 
                                    label="Reviewed" 
                                    size="small" 
                                    color="warning" 
                                    sx={{ ml: 1 }}
                                  />
                                )}
                              </Typography>
                              <Typography 
                                variant="subtitle2" 
                                color={transaction.amount > 0 ? 'success.main' : 'text.primary'}
                                fontWeight="bold"
                              >
                                {transaction.amount > 0 ? '+' : ''}{formatCurrency(transaction.amount)}
                              </Typography>
                            </Box>
                          }
                          secondary={
                            <Typography variant="caption" color="text.secondary">
                              {formatTime(transaction.timestamp)} • {transaction.status}
                            </Typography>
                          }
                        />
                      </ListItem>
                    ))}
                  </List>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>

          {/* Spending Analysis */}
          <Grid item xs={12}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.5 }}
            >
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Quick Analytics
                  </Typography>
                  <Grid container spacing={3}>
                    <Grid item xs={12} sm={4}>
                      <Box textAlign="center" p={2}>
                        <Avatar sx={{ bgcolor: '#4caf50', width: 56, height: 56, mx: 'auto', mb: 1 }}>
                          <CheckCircle />
                        </Avatar>
                        <Typography variant="h6" fontWeight="bold">
                          {recentTransactions.filter(t => t.status === 'Completed').length}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Successful Transactions
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={12} sm={4}>
                      <Box textAlign="center" p={2}>
                        <Avatar sx={{ bgcolor: '#ff9800', width: 56, height: 56, mx: 'auto', mb: 1 }}>
                          <Warning />
                        </Avatar>
                        <Typography variant="h6" fontWeight="bold">
                          {recentTransactions.filter(t => t.flagged).length}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Flagged for Review
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={12} sm={4}>
                      <Box textAlign="center" p={2}>
                        <Avatar sx={{ bgcolor: '#2196f3', width: 56, height: 56, mx: 'auto', mb: 1 }}>
                          <Shield />
                        </Avatar>
                        <Typography variant="h6" fontWeight="bold">
                          99.94%
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Fraud Detection Rate
                        </Typography>
                      </Box>
                    </Grid>
                  </Grid>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        </Grid>

        {/* Fraud Alert Dialog */}
        <Dialog open={showFraudDialog} onClose={() => setShowFraudDialog(false)} maxWidth="sm" fullWidth>
          <DialogTitle>🚨 Fraud Detection Alerts</DialogTitle>
          <DialogContent>
            <List>
              {fraudAlerts.map((alert, index) => (
                <ListItem key={alert.id} divider={index < fraudAlerts.length - 1}>
                  <ListItemIcon>
                    <Avatar sx={{ bgcolor: alert.severity === 'high' ? '#f44336' : '#ff9800', width: 40, height: 40 }}>
                      <Warning />
                    </Avatar>
                  </ListItemIcon>
                  <ListItemText
                    primary={
                      <Typography variant="subtitle1" fontWeight="bold">
                        {alert.description}
                      </Typography>
                    }
                    secondary={
                      <Box>
                        <Typography variant="body2" color="text.secondary">
                          {alert.type} • {alert.amount}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          {alert.timestamp.toLocaleString()}
                        </Typography>
                      </Box>
                    }
                  />
                </ListItem>
              ))}
            </List>
          </DialogContent>
          <DialogActions>
            <Button onClick={() => setShowFraudDialog(false)}>Close</Button>
          </DialogActions>
        </Dialog>
      </motion.div>
    </Container>
  );
};

export default Dashboard;
