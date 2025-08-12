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
  IconButton,
  Alert,
  AlertTitle,
  Switch,
  FormControlLabel,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Divider
} from '@mui/material';
import {
  AccountBalance,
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
  
  const [showFraudDialog, setShowFraudDialog] = useState(false);
  const [selectedAlert, setSelectedAlert] = useState(null);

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
      color: '#d32f2f'
    },
    {
      id: 4,
      type: 'Vodafone Cash',
      bank: 'Vodafone',
      last4: '9876',
      balance: 440.00,
      primary: false,
      color: '#e53935'
    }
  ];

  const recentTransactions = [
    {
      id: 'TX001',
      description: 'MTN Airtime Purchase',
      amount: -20.00,
      type: 'mobile',
      timestamp: new Date(Date.now() - 30 * 60000),
      status: 'completed'
    },
    {
      id: 'TX002',
      description: 'Shoprite Payment',
      amount: -85.50,
      type: 'retail',
      timestamp: new Date(Date.now() - 2 * 60 * 60000),
      status: 'completed'
    },
    {
      id: 'TX003',
      description: 'Salary Credit',
      amount: 2500.00,
      type: 'salary',
      timestamp: new Date(Date.now() - 24 * 60 * 60000),
      status: 'completed'
    },
    {
      id: 'TX004',
      description: 'University Fees',
      amount: -800.00,
      type: 'education',
      timestamp: new Date(Date.now() - 2 * 24 * 60 * 60000),
      status: 'completed',
      flagged: true
    }
  ];

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-GH', {
      style: 'currency',
      currency: 'GHS',
      minimumFractionDigits: 2
    }).format(amount);
  };

  const formatTime = (timestamp) => {
    return timestamp.toLocaleString('en-GH', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'high': return '#d32f2f';
      case 'medium': return '#ed6c02';
      case 'low': return '#2e7d32';
      default: return '#1976d2';
    }
  };

  const handleFraudAlertClick = (alert) => {
    setSelectedAlert(alert);
    setShowFraudDialog(true);
  };

  return (
    <Container maxWidth="xl" sx={{ py: 3 }}>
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
            <Chip 
              icon={<Shield />} 
              label="99.94% Fraud Protection Active" 
              color="success" 
              variant="outlined" 
            />
          </Box>
        </Box>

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
                <Button color="inherit" size="small" onClick={() => setShowFraudDialog(true)}>
                  View All
                </Button>
              }
            >
              <AlertTitle>Fraud Protection Active</AlertTitle>
              {fraudAlerts.length} security alert(s) detected. Your account is protected.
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
                overflow: 'visible'
              }}>
                <CardContent sx={{ p: 3 }}>
                  <Box display="flex" justifyContent="space-between" alignItems="flex-start">
                    <Box>
                      <Typography variant="subtitle2" sx={{ opacity: 0.9 }}>
                        Total Balance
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
                  <Typography variant="h6" gutterBottom>
                    Quick Actions
                  </Typography>
                  <Grid container spacing={2}>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="outlined"
                        startIcon={<Send />}
                        sx={{ py: 2 }}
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
                      >
                        Pay Bills
                      </Button>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="outlined"
                        startIcon={<Speed />}
                        sx={{ py: 2 }}
                      >
                        Analytics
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
                    Linked Cards & Accounts
                  </Typography>
                  <List>
                    {linkedCards.map((card, index) => (
                      <ListItem
                        key={card.id}
                        sx={{
                          border: card.primary ? `2px solid ${card.color}` : '1px solid #e0e0e0',
                          borderRadius: 2,
                          mb: 1,
                          bgcolor: card.primary ? 'rgba(25, 118, 210, 0.05)' : 'white'
                        }}
                      >
                        <ListItemIcon>
                          <Avatar sx={{ bgcolor: card.color, width: 40, height: 40 }}>
                            {card.type.includes('MoMo') || card.type.includes('Cash') ? 
                              <PhoneAndroid /> : <CreditCard />
                            }
                          </Avatar>
                        </ListItemIcon>
                        <ListItemText
                          primary={
                            <Box display="flex" alignItems="center" gap={1}>
                              <Typography variant="subtitle2">
                                {card.bank} •••• {card.last4}
                              </Typography>
                              {card.primary && <Chip label="Primary" size="small" color="primary" />}
                            </Box>
                          }
                          secondary={
                            <Typography variant="body2" color="text.secondary">
                              Balance: {formatCurrency(card.balance)}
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

          {/* Transaction History */}
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.4 }}
            >
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Recent Transactions
                  </Typography>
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
                  <Button fullWidth variant="outlined" sx={{ mt: 2 }}>
                    View All Transactions
                  </Button>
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
                    Spending Analysis
                  </Typography>
                  <Grid container spacing={3}>
                    <Grid item xs={12} sm={6} md={3}>
                      <Box textAlign="center" p={2} border="1px solid #e0e0e0" borderRadius={2}>
                        <Typography variant="h4" color="#CE1126" fontWeight="bold">
                          {formatCurrency(1205.50)}
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          This Month
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={12} sm={6} md={3}>
                      <Box textAlign="center" p={2} border="1px solid #e0e0e0" borderRadius={2}>
                        <Typography variant="h4" color="#FCD116" fontWeight="bold">
                          {formatCurrency(2890.25)}
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          Last Month
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={12} sm={6} md={3}>
                      <Box textAlign="center" p={2} border="1px solid #e0e0e0" borderRadius={2}>
                        <Typography variant="h4" color="#006B3F" fontWeight="bold">
                          58%
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          Savings Rate
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={12} sm={6} md={3}>
                      <Box textAlign="center" p={2} border="1px solid #e0e0e0" borderRadius={2}>
                        <Typography variant="h4" color="#1976d2" fontWeight="bold">
                          12
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          Categories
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
        <Dialog 
          open={showFraudDialog} 
          onClose={() => setShowFraudDialog(false)}
          maxWidth="md"
          fullWidth
        >
          <DialogTitle>
            <Box display="flex" alignItems="center" gap={2}>
              <Security color="warning" />
              Fraud Protection Alerts
            </Box>
          </DialogTitle>
          <DialogContent>
            <Typography variant="body2" color="text.secondary" paragraph>
              Our AI-powered fraud detection system (99.94% accuracy) has identified the following security events:
            </Typography>
            {fraudAlerts.map((alert) => (
              <Card key={alert.id} sx={{ mb: 2, border: `1px solid ${getSeverityColor(alert.severity)}` }}>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="flex-start">
                    <Box>
                      <Typography variant="h6" color={getSeverityColor(alert.severity)}>
                        {alert.type}
                      </Typography>
                      <Typography variant="body1" paragraph>
                        {alert.description}
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        {alert.amount && `Amount: ${alert.amount}`}
                        {alert.count && `Details: ${alert.count}`}
                      </Typography>
                      <Typography variant="caption" color="text.secondary">
                        {formatTime(alert.timestamp)}
                      </Typography>
                    </Box>
                    <Chip
                      label={alert.severity.toUpperCase()}
                      color={alert.severity === 'high' ? 'error' : alert.severity === 'medium' ? 'warning' : 'success'}
                      size="small"
                    />
                  </Box>
                </CardContent>
              </Card>
            ))}
          </DialogContent>
          <DialogActions>
            <Button onClick={() => setShowFraudDialog(false)}>Close</Button>
            <Button variant="contained" startIcon={<CheckCircle />}>
              Mark as Reviewed
            </Button>
          </DialogActions>
        </Dialog>
      </motion.div>
    </Container>
  );
};

export default Dashboard;
