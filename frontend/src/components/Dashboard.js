import React, { useState, useEffect, useCallback } from 'react';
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
  DialogActions,
  TextField,
  InputAdornment,
  Menu,
  MenuItem,
  IconButton,
  Tooltip,
  Divider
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
  Speed,
  ArrowUpward,
  ArrowDownward,
  Search,
  FilterList,
  GetApp,
  Refresh,
  NotificationsActive
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import QLoader from './QLoader';
import { useUserContext } from '../App';

const Dashboard = () => {
  const { user, updateBalance } = useUserContext();
  
  const [showBalance, setShowBalance] = useState(true);
  const [liveMode, setLiveMode] = useState(false);
  const [lastAction, setLastAction] = useState('');
  const [processing, setProcessing] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');
  const [filterAnchorEl, setFilterAnchorEl] = useState(null);
  const [transactionFilter, setTransactionFilter] = useState('all');
  const [sortOrder, setSortOrder] = useState('newest');
  const [balanceDelta, setBalanceDelta] = useState(0);
  const [showBalanceDelta, setShowBalanceDelta] = useState(false);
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

  const applyTransactionToBalance = useCallback((tx) => {
    if (tx.status === 'Completed') {
      const delta = tx.amount;
      const newBalance = parseFloat((user.balance + delta).toFixed(2));
      updateBalance(newBalance);
      setBalanceDelta(delta);
      setShowBalanceDelta(true);
      // Hide the delta after a short time
      setTimeout(() => setShowBalanceDelta(false), 2000);
    }
  }, [user.balance, updateBalance]);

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
    setProcessing(true);
    const transaction = generateRandomTransaction();
    transaction.description = 'Quick Send Money';
    transaction.amount = -(Math.random() * 1000 + 50);
  transaction.status = 'Completed';
    setRecentTransactions(prev => [transaction, ...prev.slice(0, 9)]);
    setLastAction(`💸 Sent GHS ${Math.abs(transaction.amount).toFixed(2)} at ${new Date().toLocaleTimeString()}`);
  applyTransactionToBalance(transaction);
    setTimeout(() => setProcessing(false), 900);
  };

  const handleQuickTopUp = () => {
    setProcessing(true);
    const transaction = generateRandomTransaction();
    transaction.description = 'Mobile Money Top Up';
    transaction.amount = Math.random() * 500 + 100;
  transaction.status = 'Completed';
    setRecentTransactions(prev => [transaction, ...prev.slice(0, 9)]);
    setLastAction(`⬆️ Topped up GHS ${transaction.amount.toFixed(2)} at ${new Date().toLocaleTimeString()}`);
  applyTransactionToBalance(transaction);
    setTimeout(() => setProcessing(false), 900);
  };

  const handleQuickPayBills = () => {
    setProcessing(true);
    const transaction = generateRandomTransaction();
    transaction.description = 'Bill Payment';
    transaction.amount = -(Math.random() * 300 + 50);
  transaction.status = 'Completed';
    setRecentTransactions(prev => [transaction, ...prev.slice(0, 9)]);
    setLastAction(`🧾 Paid bill GHS ${Math.abs(transaction.amount).toFixed(2)} at ${new Date().toLocaleTimeString()}`);
  applyTransactionToBalance(transaction);
    setTimeout(() => setProcessing(false), 900);
  };

  const handleSimulateFraud = () => {
    setProcessing(true);
    const fraudAlert = generateFraudAlert();
    const fraudTransaction = generateRandomTransaction();
    fraudTransaction.status = 'Blocked';
    fraudTransaction.flagged = true;
    fraudTransaction.description = '🚨 Suspicious Activity Detected';
    
    setFraudAlerts(prev => [fraudAlert, ...prev.slice(0, 4)]);
    setRecentTransactions(prev => [fraudTransaction, ...prev.slice(0, 9)]);
  setLastAction(`🚨 Fraud detected and blocked at ${new Date().toLocaleTimeString()}`);
  setTimeout(() => setProcessing(false), 900);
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

          // Apply to balance only when completed
          applyTransactionToBalance(transaction);
        }
      }, 3000);
    }
    return () => clearInterval(interval);
  }, [liveMode, applyTransactionToBalance]);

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
    }).format(amount).replace('GH₵', '₵'); // Remove the "GH" prefix, keep only ₵
  };

  const formatTime = (date) => {
    return date.toLocaleTimeString('en-US', {
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  // Filter and search functions
  const filterTransactions = (transactions) => {
    let filtered = transactions;

    // Apply search filter
    if (searchTerm) {
      filtered = filtered.filter(tx => 
        tx.description.toLowerCase().includes(searchTerm.toLowerCase()) ||
        tx.status.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    // Apply status filter
    if (transactionFilter !== 'all') {
      filtered = filtered.filter(tx => {
        switch (transactionFilter) {
          case 'completed': return tx.status === 'Completed';
          case 'pending': return tx.status === 'Under Review';
          case 'flagged': return tx.flagged;
          case 'income': return tx.amount > 0;
          case 'expense': return tx.amount < 0;
          default: return true;
        }
      });
    }

    // Apply sorting
    filtered.sort((a, b) => {
      switch (sortOrder) {
        case 'newest': return new Date(b.timestamp) - new Date(a.timestamp);
        case 'oldest': return new Date(a.timestamp) - new Date(b.timestamp);
        case 'highest': return b.amount - a.amount;
        case 'lowest': return a.amount - b.amount;
        default: return 0;
      }
    });

    return filtered;
  };

  const exportTransactions = () => {
    const filtered = filterTransactions(recentTransactions);
    const csvContent = "data:text/csv;charset=utf-8," 
      + "Date,Description,Amount,Status,Flagged\n"
      + filtered.map(tx => 
          `${tx.timestamp.toISOString()},${tx.description},${tx.amount},${tx.status},${tx.flagged}`
        ).join("\n");
    
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement("a");
    link.setAttribute("href", encodedUri);
    link.setAttribute("download", "transactions.csv");
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const filteredTransactions = filterTransactions(recentTransactions);

  // open fraud dialog from banner

  return (
    <Container 
      maxWidth="xl" 
      sx={{ 
        py: { xs: 2, sm: 3, md: 4, lg: 5 },
        px: { xs: 2, sm: 3, md: 4, lg: 6, xl: 8 }
      }}
    >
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
        {/* Box 0: Header Container */}
        <Box sx={{
          mb: { xs: 3, sm: 4 },
          p: { xs: 2, sm: 3 },
          borderRadius: 3,
          background: (theme) => theme.palette.mode === 'dark'
            ? 'rgba(255,255,255,0.02)'
            : 'rgba(127,83,255,0.02)',
          border: (theme) => theme.palette.mode === 'dark'
            ? '1px solid rgba(255,255,255,0.05)'
            : '1px solid rgba(127,83,255,0.08)',
          backdropFilter: 'blur(10px)'
        }}>
          {/* Header - Modern Fintech Design */}
          <Box display="flex" justifyContent="space-between" alignItems="center" sx={{
            px: { xs: 1, sm: 0 }
          }}>
          <Box>
            <Typography 
              variant="h4" 
              sx={{ 
                fontWeight: 700, 
                color: (theme) => theme.palette.mode === 'dark' 
                  ? '#ffffff' 
                  : theme.palette.primary.main,
                letterSpacing: '-0.02em',
                mb: 1,
                fontSize: { xs: '1.75rem', sm: '2.125rem' },
                textShadow: (theme) => theme.palette.mode === 'dark' 
                  ? '0 0 20px rgba(127,83,255,0.5)' 
                  : '0 2px 4px rgba(127,83,255,0.2)'
              }}
            >
              Welcome {user.name}
            </Typography>
            <Typography 
              variant="subtitle1" 
              sx={{ 
                color: 'text.secondary',
                fontWeight: 500,
                fontSize: { xs: '0.9rem', sm: '1rem' }
              }}
            >
              Account: {user.accountNumber} | Secured by Quantum Encryption
            </Typography>
          </Box>
          <Box display="flex" alignItems="center" gap={2} sx={{
            flexDirection: { xs: 'column', sm: 'row' },
            alignItems: { xs: 'flex-end', sm: 'center' }
          }}>
            <Tooltip title={`${fraudAlerts.length} notifications`}>
              <IconButton 
                onClick={() => setShowFraudDialog(true)}
                sx={{ 
                  position: 'relative',
                  background: 'linear-gradient(135deg, rgba(127,83,255,0.1), rgba(95,214,190,0.1))',
                  border: '1px solid rgba(127,83,255,0.2)',
                  borderRadius: '12px',
                  '&:hover': {
                    background: 'linear-gradient(135deg, rgba(127,83,255,0.2), rgba(95,214,190,0.2))',
                    transform: 'scale(1.05)'
                  }
                }}
              >
                <NotificationsActive />
                {fraudAlerts.length > 0 && (
                  <Box
                    sx={{
                      position: 'absolute',
                      top: 6,
                      right: 6,
                      width: 18,
                      height: 18,
                      borderRadius: '50%',
                      bgcolor: 'error.main',
                      color: 'white',
                      fontSize: '0.75rem',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      boxShadow: '0 2px 8px rgba(244,67,54,0.3)'
                    }}
                  >
                    {fraudAlerts.length}
                  </Box>
                )}
              </IconButton>
            </Tooltip>
            {liveMode && (
              <Chip 
                icon={<Speed />} 
                label="🔴 Live Mode Active" 
                sx={{ 
                  background: 'linear-gradient(135deg, #4caf50, #66bb6a)',
                  color: 'white',
                  fontWeight: 600,
                  boxShadow: '0 4px 12px rgba(76,175,80,0.3)',
                  animation: 'pulse 2s infinite',
                  fontSize: { xs: '0.7rem', sm: '0.8rem' }
                }}
              />
            )}
            <Chip 
              icon={<Shield />} 
              label="99.94% Fraud Protection Active" 
              sx={{
                background: 'linear-gradient(135deg, rgba(127,83,255,0.1), rgba(95,214,190,0.1))',
                border: '1px solid rgba(127,83,255,0.3)',
                color: 'primary.main',
                fontWeight: 600,
                fontSize: { xs: '0.7rem', sm: '0.8rem' }
              }}
              variant="outlined" 
            />
          </Box>
        </Box>

        {/* Last Action Alert */}
        {lastAction && (
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            style={{ marginBottom: 32 }}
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
              sx={{ borderRadius: 3 }}
            >
              <AlertTitle>Latest Action</AlertTitle>
              {lastAction}
            </Alert>
          </motion.div>
        )}
        </Box>

        {/* Box 1: Balance & Quick Actions Container */}
        <Box sx={{
          mb: { xs: 3, sm: 4 },
          p: { xs: 2, sm: 3 },
          borderRadius: 3,
          background: (theme) => theme.palette.mode === 'dark'
            ? 'rgba(255,255,255,0.02)'
            : 'rgba(127,83,255,0.02)',
          border: (theme) => theme.palette.mode === 'dark'
            ? '1px solid rgba(255,255,255,0.05)'
            : '1px solid rgba(127,83,255,0.08)',
          backdropFilter: 'blur(10px)'
        }}>
          <Grid container spacing={{ xs: 2, sm: 3, md: 3 }}>
          {/* Balance Card */}
          <Grid item xs={12} sm={12} md={5} lg={4} xl={4}>
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.1 }}
            >
              <Card sx={{ 
                background: (theme) => theme.palette.mode === 'dark'
                  ? 'linear-gradient(135deg, rgba(127,83,255,0.15) 0%, rgba(95,214,190,0.15) 100%)'
                  : 'linear-gradient(135deg, rgba(127,83,255,0.1) 0%, rgba(95,214,190,0.1) 100%)',
                backdropFilter: 'blur(20px)',
                border: (theme) => theme.palette.mode === 'dark'
                  ? '1px solid rgba(255,255,255,0.1)'
                  : '1px solid rgba(127,83,255,0.2)',
                borderRadius: 4,
                boxShadow: (theme) => theme.palette.mode === 'dark'
                  ? '0 20px 40px rgba(127,83,255,0.15), 0 8px 32px rgba(0,0,0,0.1)'
                  : '0 20px 40px rgba(127,83,255,0.1), 0 8px 32px rgba(0,0,0,0.06)',
                position: 'relative',
                overflow: 'hidden',
                height: { xs: 'auto', md: '240px' },
                display: 'flex',
                flexDirection: 'column',
                '&::before': {
                  content: '""',
                  position: 'absolute',
                  top: 0,
                  left: 0,
                  right: 0,
                  height: '4px',
                  background: 'linear-gradient(90deg, #7f53ff 0%, #5fd6be 100%)'
                }
              }}>
                <CardContent sx={{ 
                  pb: { xs: 3, sm: 4 }, 
                  pt: { xs: 3, sm: 4 },
                  px: { xs: 3, sm: 4 },
                  flex: 1,
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: 'space-between'
                }}>
                  <Box 
                    display="flex" 
                    justifyContent="space-between" 
                    alignItems="flex-start"
                    flexDirection={{ xs: 'row', sm: 'row' }}
                  >
                    <Box flex={1}>
                      <Typography 
                        variant="subtitle2" 
                        sx={{ 
                          opacity: 0.8, 
                          fontSize: { xs: '0.75rem', sm: '0.875rem' },
                          fontWeight: 500,
                          color: 'text.secondary'
                        }}
                      >
                        Available Balance
                      </Typography>
                      <Typography 
                        variant="h4" 
                        sx={{ 
                          mt: 1,
                          fontSize: { xs: '1.75rem', sm: '2.25rem', md: '2.5rem' },
                          fontWeight: 700,
                          color: (theme) => theme.palette.mode === 'dark' 
                            ? '#ffffff' 
                            : theme.palette.secondary.main,
                          letterSpacing: '-0.02em',
                          textShadow: (theme) => theme.palette.mode === 'dark' 
                            ? '0 0 20px rgba(95,214,190,0.5)' 
                            : '0 2px 4px rgba(0,200,150,0.2)'
                        }}
                      >
                        {showBalance ? formatCurrency(user.balance) : '••••••'}
                      </Typography>
                      {showBalance && (
                        <Box display="flex" alignItems="center" gap={1} sx={{ mt: 0.5 }}>
                          {showBalanceDelta && (
                            <Chip
                              size="small"
                              icon={balanceDelta >= 0 ? <ArrowUpward /> : <ArrowDownward />}
                              label={`${balanceDelta >= 0 ? '+' : ''}${formatCurrency(balanceDelta)}`}
                              sx={{
                                background: balanceDelta >= 0 
                                  ? 'linear-gradient(135deg, #4caf50, #66bb6a)' 
                                  : 'linear-gradient(135deg, #f44336, #ef5350)',
                                color: 'white',
                                fontWeight: 600,
                                boxShadow: '0 4px 12px rgba(0,0,0,0.15)',
                                '& .MuiChip-icon': { color: 'white' }
                              }}
                            />
                          )}
                        </Box>
                      )}
                      <FormControlLabel
                        control={
                          <Switch
                            checked={showBalance}
                            onChange={(e) => setShowBalance(e.target.checked)}
                            size="small"
                            sx={{ 
                              '& .MuiSwitch-switchBase.Mui-checked': {
                                color: '#7f53ff'
                              },
                              '& .MuiSwitch-switchBase.Mui-checked + .MuiSwitch-track': {
                                backgroundColor: '#7f53ff'
                              }
                            }}
                          />
                        }
                        label={
                          <Box display="flex" alignItems="center" gap={1}>
                            {showBalance ? <Visibility fontSize="small" /> : <VisibilityOff fontSize="small" />}
                            <Typography variant="caption" sx={{ fontSize: { xs: '0.7rem', sm: '0.75rem' } }}>
                              {showBalance ? 'Hide' : 'Show'}
                            </Typography>
                          </Box>
                        }
                        sx={{ 
                          mt: { xs: 1, sm: 2 }, 
                          '& .MuiFormControlLabel-label': { 
                            color: 'text.secondary', 
                            fontSize: { xs: '0.7rem', sm: '0.75rem' }
                          } 
                        }}
                      />
                    </Box>
                    <Avatar sx={{ 
                      background: 'linear-gradient(135deg, #7f53ff 0%, #5fd6be 100%)',
                      width: { xs: 56, sm: 64 }, 
                      height: { xs: 56, sm: 64 },
                      boxShadow: '0 8px 24px rgba(127,83,255,0.3)',
                      border: '2px solid rgba(255,255,255,0.2)',
                      fontSize: { xs: '1.2rem', sm: '1.5rem' },
                      fontWeight: 700,
                      color: 'white'
                    }}>
                      <AttachMoney sx={{ fontSize: { xs: '1.5rem', sm: '2rem' } }} />
                    </Avatar>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>

          {/* Quick Actions */}
          <Grid item xs={12} sm={12} md={7} lg={8} xl={8}>
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.2 }}
            >
              <Card sx={{ height: { xs: 'auto', md: '240px' }, display: 'flex', flexDirection: 'column' }}>
                <CardContent sx={{ pb: { xs: 2, sm: 3 }, flex: 1, display: 'flex', flexDirection: 'column' }}>
                  <Box 
                    display="flex" 
                    justifyContent="space-between" 
                    alignItems="center" 
                    mb={{ xs: 2, sm: 2 }}
                    flexDirection={{ xs: 'column', sm: 'row' }}
                    gap={{ xs: 1, sm: 0 }}
                  >
                    <Typography variant="h6" sx={{ 
                      fontWeight: 600,
                      color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : 'inherit'
                    }}>
                      Quick Actions
                    </Typography>
                    <Box display="flex" alignItems="center" gap={2}>
                      {processing && <QLoader size={22} color="#6a6cff" duration={1.2} text="Processing" />}
                      <Tooltip title="Refresh data">
                        <IconButton 
                          size="small" 
                          onClick={() => {
                            setProcessing(true);
                            setTimeout(() => setProcessing(false), 1000);
                            setLastAction(`🔄 Data refreshed at ${new Date().toLocaleTimeString()}`);
                          }}
                        >
                          <Refresh />
                        </IconButton>
                      </Tooltip>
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
                  </Box>
                  
                  <Grid container spacing={{ xs: 2, sm: 3 }}>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="contained"
                        startIcon={<Send fontSize="small" />}
                        sx={{ 
                          py: { xs: 1.5, sm: 2 },
                          px: { xs: 2, sm: 3 },
                          borderRadius: '32px',
                          fontSize: { xs: '0.8rem', sm: '0.9rem' },
                          fontWeight: 600,
                          color: '#fff',
                          background: 'linear-gradient(135deg, #7f53ff 0%, #5fd6be 100%)',
                          boxShadow: '0 4px 16px rgba(127,83,255,0.3)',
                          transition: 'all 0.2s cubic-bezier(0.4, 0, 0.2, 1)',
                          '&:hover': {
                            transform: 'scale(1.02)',
                            boxShadow: '0 6px 20px rgba(127,83,255,0.4)',
                            filter: 'brightness(1.1)'
                          },
                          '&:disabled': {
                            background: 'linear-gradient(135deg, #999 0%, #666 100%)',
                            color: 'rgba(255,255,255,0.6)'
                          },
                          '& .MuiButton-startIcon': {
                            margin: { xs: '0 4px 0 0', sm: '0 8px 0 0' }
                          }
                        }}
                        onClick={handleQuickSendMoney}
                        disabled={processing}
                      >
                        <Box sx={{ display: { xs: 'none', sm: 'inline' } }}>Send Money</Box>
                        <Box sx={{ display: { xs: 'inline', sm: 'none' } }}>Send</Box>
                      </Button>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="contained"
                        startIcon={<Add fontSize="small" />}
                        sx={{ 
                          py: { xs: 1.5, sm: 2 },
                          px: { xs: 2, sm: 3 },
                          borderRadius: '32px',
                          fontSize: { xs: '0.8rem', sm: '0.9rem' },
                          fontWeight: 600,
                          color: '#fff',
                          background: 'linear-gradient(135deg, #5fd6be 0%, #4caf50 100%)',
                          boxShadow: '0 4px 16px rgba(95,214,190,0.3)',
                          transition: 'all 0.2s cubic-bezier(0.4, 0, 0.2, 1)',
                          '&:hover': {
                            transform: 'scale(1.02)',
                            boxShadow: '0 6px 20px rgba(95,214,190,0.4)',
                            filter: 'brightness(1.1)'
                          },
                          '&:disabled': {
                            background: 'linear-gradient(135deg, #999 0%, #666 100%)',
                            color: 'rgba(255,255,255,0.6)'
                          },
                          '& .MuiButton-startIcon': {
                            margin: { xs: '0 4px 0 0', sm: '0 8px 0 0' }
                          }
                        }}
                        onClick={handleQuickTopUp}
                        disabled={processing}
                      >
                        <Box sx={{ display: { xs: 'none', sm: 'inline' } }}>Top Up</Box>
                        <Box sx={{ display: { xs: 'inline', sm: 'none' } }}>Top Up</Box>
                      </Button>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="contained"
                        startIcon={<Receipt fontSize="small" />}
                        sx={{ 
                          py: { xs: 1.5, sm: 2 },
                          px: { xs: 2, sm: 3 },
                          borderRadius: '32px',
                          fontSize: { xs: '0.8rem', sm: '0.9rem' },
                          fontWeight: 600,
                          color: '#fff',
                          background: 'linear-gradient(135deg, #ff9800 0%, #f57c00 100%)',
                          boxShadow: '0 4px 16px rgba(255,152,0,0.3)',
                          transition: 'all 0.2s cubic-bezier(0.4, 0, 0.2, 1)',
                          '&:hover': {
                            transform: 'scale(1.02)',
                            boxShadow: '0 6px 20px rgba(255,152,0,0.4)',
                            filter: 'brightness(1.1)'
                          },
                          '&:disabled': {
                            background: 'linear-gradient(135deg, #999 0%, #666 100%)',
                            color: 'rgba(255,255,255,0.6)'
                          },
                          '& .MuiButton-startIcon': {
                            margin: { xs: '0 4px 0 0', sm: '0 8px 0 0' }
                          }
                        }}
                        onClick={handleQuickPayBills}
                        disabled={processing}
                      >
                        <Box sx={{ display: { xs: 'none', sm: 'inline' } }}>Pay Bills</Box>
                        <Box sx={{ display: { xs: 'inline', sm: 'none' } }}>Bills</Box>
                      </Button>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Button
                        fullWidth
                        variant="contained"
                        startIcon={<Security fontSize="small" />}
                        sx={{ 
                          py: { xs: 1.5, sm: 2 },
                          px: { xs: 2, sm: 3 },
                          borderRadius: '32px',
                          fontSize: { xs: '0.8rem', sm: '0.9rem' },
                          fontWeight: 600,
                          color: '#fff',
                          background: 'linear-gradient(135deg, #ff5722 0%, #d32f2f 100%)',
                          boxShadow: '0 4px 16px rgba(255,87,34,0.3)',
                          transition: 'all 0.2s cubic-bezier(0.4, 0, 0.2, 1)',
                          '&:hover': {
                            transform: 'scale(1.02)',
                            boxShadow: '0 6px 20px rgba(255,87,34,0.4)',
                            filter: 'brightness(1.1)'
                          },
                          '&:disabled': {
                            background: 'linear-gradient(135deg, #999 0%, #666 100%)',
                            color: 'rgba(255,255,255,0.6)'
                          },
                          '& .MuiButton-startIcon': {
                            margin: { xs: '0 4px 0 0', sm: '0 8px 0 0' }
                          }
                        }}
                        onClick={handleSimulateFraud}
                        disabled={processing}
                      >
                        <Box sx={{ display: { xs: 'none', sm: 'inline' } }}>Test Fraud</Box>
                        <Box sx={{ display: { xs: 'inline', sm: 'none' } }}>Test</Box>
                      </Button>
                    </Grid>
                  </Grid>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        </Grid>
        </Box>

        {/* Box 2: Accounts & Transactions Container */}
        <Box sx={{
          mb: { xs: 3, sm: 4 },
          p: { xs: 2, sm: 3 },
          borderRadius: 3,
          background: (theme) => theme.palette.mode === 'dark'
            ? 'rgba(255,255,255,0.02)'
            : 'rgba(127,83,255,0.02)',
          border: (theme) => theme.palette.mode === 'dark'
            ? '1px solid rgba(255,255,255,0.05)'
            : '1px solid rgba(127,83,255,0.08)',
          backdropFilter: 'blur(10px)'
        }}>

        {/* Second Row - Linked Accounts and Transactions side by side with compact sizing */}
        <Grid container spacing={{ xs: 2, sm: 3, md: 3 }} sx={{ mb: { xs: 3, sm: 4 } }}>
          {/* Linked Accounts */}
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
            >
              <Card sx={{ height: { xs: 'auto', md: '350px' }, display: 'flex', flexDirection: 'column' }}>
                <CardContent sx={{ pb: { xs: 2, sm: 3 }, flex: 1, display: 'flex', flexDirection: 'column' }}>
                  <Typography variant="h6" gutterBottom sx={{ 
                    fontSize: { xs: '1.1rem', sm: '1.25rem' }, 
                    fontWeight: 600,
                    color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : 'inherit'
                  }}>
                    Linked Accounts
                  </Typography>
                  <List sx={{ flex: 1, overflow: 'auto' }}>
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
              <Card sx={{ height: { xs: 'auto', md: '350px' }, display: 'flex', flexDirection: 'column' }}>
                <CardContent sx={{ pb: { xs: 2, sm: 3 }, flex: 1, display: 'flex', flexDirection: 'column' }}>
                  <Box 
                    display="flex" 
                    justifyContent="space-between" 
                    alignItems="center" 
                    mb={{ xs: 2, sm: 2 }}
                    flexDirection={{ xs: 'column', sm: 'row' }}
                    gap={{ xs: 1, sm: 0 }}
                  >
                    <Typography variant="h6" sx={{ 
                      fontSize: { xs: '1.1rem', sm: '1.25rem' }, 
                      fontWeight: 600,
                      color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : 'inherit'
                    }}>
                      Recent Transactions
                    </Typography>
                    <Box display="flex" alignItems="center" gap={1}>
                      {liveMode && (
                        <Chip 
                          icon={<Speed fontSize="small" />}
                          label="Auto-updating"
                          size="small"
                          color="success"
                          variant="outlined"
                        />
                      )}
                      <Tooltip title="Filter transactions">
                        <IconButton 
                          size="small"
                          onClick={(e) => setFilterAnchorEl(e.currentTarget)}
                        >
                          <FilterList />
                        </IconButton>
                      </Tooltip>
                      <Tooltip title="Export transactions">
                        <IconButton size="small" onClick={exportTransactions}>
                          <GetApp />
                        </IconButton>
                      </Tooltip>
                    </Box>
                  </Box>
                  
                  {/* Search Bar */}
                  <TextField
                    fullWidth
                    size="small"
                    placeholder="Search transactions..."
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    InputProps={{
                      startAdornment: (
                        <InputAdornment position="start">
                          <Search fontSize="small" />
                        </InputAdornment>
                      ),
                    }}
                    sx={{ mb: 2 }}
                  />
                  <List>
                    {filteredTransactions.length === 0 ? (
                      <ListItem>
                        <ListItemText
                          primary="No transactions found"
                          secondary="Try adjusting your search or filters"
                        />
                      </ListItem>
                    ) : (
                      filteredTransactions.map((transaction) => (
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
                    )))}
                  </List>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        </Grid>
        </Box>

        {/* Box 3: Analytics Container */}
        <Box sx={{
          mb: { xs: 3, sm: 4 },
          p: { xs: 2, sm: 3 },
          borderRadius: 3,
          background: (theme) => theme.palette.mode === 'dark'
            ? 'rgba(255,255,255,0.02)'
            : 'rgba(127,83,255,0.02)',
          border: (theme) => theme.palette.mode === 'dark'
            ? '1px solid rgba(255,255,255,0.05)'
            : '1px solid rgba(127,83,255,0.08)',
          backdropFilter: 'blur(10px)'
        }}>

        {/* Third Row - Analytics Section (Full Width) with compact sizing */}
        <Grid container spacing={{ xs: 2, sm: 3, md: 3 }} sx={{ mb: { xs: 3, sm: 4 } }}>
          <Grid item xs={12}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.5 }}
            >
              <Card>
                <CardContent sx={{ pb: { xs: 2, sm: 3 }, pt: { xs: 2, sm: 3 } }}>
                  <Box sx={{ 
                    display: 'flex', 
                    justifyContent: 'center',
                    width: '100%',
                    mb: 2
                  }}>
                    <Typography variant="h6" gutterBottom sx={{ 
                      fontSize: { xs: '1.1rem', sm: '1.25rem' }, 
                      fontWeight: 600,
                      color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : 'inherit'
                    }}>
                      Quick Analytics Overview
                    </Typography>
                  </Box>
                  <Box sx={{ 
                    display: 'flex', 
                    justifyContent: 'center',
                    width: '100%' 
                  }}>
                    <Grid container spacing={2} sx={{ maxWidth: '600px' }}>
                    <Grid item xs={6} sm={3}>
                      <Box textAlign="center" p={1}>
                        <Avatar sx={{ 
                          background: 'linear-gradient(135deg, #4caf50, #66bb6a)',
                          width: 48, 
                          height: 48, 
                          mx: 'auto', 
                          mb: 1,
                          boxShadow: '0 4px 12px rgba(76,175,80,0.3)'
                        }}>
                          <CheckCircle />
                        </Avatar>
                        <Typography variant="h6" fontWeight="bold" sx={{ 
                          color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : '#333'
                        }}>
                          {recentTransactions.filter(t => t.status === 'Completed').length}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Successful Transactions
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Box textAlign="center" p={1}>
                        <Avatar sx={{ 
                          background: 'linear-gradient(135deg, #ff9800, #ffb74d)',
                          width: 48, 
                          height: 48, 
                          mx: 'auto', 
                          mb: 1,
                          boxShadow: '0 4px 12px rgba(255,152,0,0.3)'
                        }}>
                          <Warning />
                        </Avatar>
                        <Typography variant="h6" fontWeight="bold" sx={{ 
                          color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : '#333'
                        }}>
                          {recentTransactions.filter(t => t.flagged).length}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Flagged for Review
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Box textAlign="center" p={1}>
                        <Avatar sx={{ 
                          background: 'linear-gradient(135deg, #7f53ff, #a259ff)',
                          width: 48, 
                          height: 48, 
                          mx: 'auto', 
                          mb: 1,
                          boxShadow: '0 4px 12px rgba(127,83,255,0.3)'
                        }}>
                          <Shield />
                        </Avatar>
                        <Typography variant="h6" fontWeight="bold" sx={{ 
                          color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : '#333'
                        }}>
                          99.94%
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Fraud Detection Rate
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={6} sm={3}>
                      <Box textAlign="center" p={1}>
                        <Avatar sx={{ 
                          background: 'linear-gradient(135deg, #5fd6be, #4caf50)',
                          width: 48, 
                          height: 48, 
                          mx: 'auto', 
                          mb: 1,
                          boxShadow: '0 4px 12px rgba(95,214,190,0.3)'
                        }}>
                          <TrendingUp />
                        </Avatar>
                        <Typography variant="h6" fontWeight="bold" sx={{ 
                          color: (theme) => theme.palette.mode === 'dark' ? '#ffffff' : '#333'
                        }}>
                          {formatCurrency(user.balance * 0.15)}
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Monthly Growth
                        </Typography>
                      </Box>
                    </Grid>
                  </Grid>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        </Grid>
        </Box>

        {/* Filter Menu */}
        <Menu
          anchorEl={filterAnchorEl}
          open={Boolean(filterAnchorEl)}
          onClose={() => setFilterAnchorEl(null)}
        >
          <MenuItem onClick={() => { setTransactionFilter('all'); setFilterAnchorEl(null); }}>
            All Transactions
          </MenuItem>
          <MenuItem onClick={() => { setTransactionFilter('completed'); setFilterAnchorEl(null); }}>
            Completed Only
          </MenuItem>
          <MenuItem onClick={() => { setTransactionFilter('pending'); setFilterAnchorEl(null); }}>
            Pending Review
          </MenuItem>
          <MenuItem onClick={() => { setTransactionFilter('flagged'); setFilterAnchorEl(null); }}>
            Flagged Transactions
          </MenuItem>
          <Divider />
          <MenuItem onClick={() => { setTransactionFilter('income'); setFilterAnchorEl(null); }}>
            Income Only
          </MenuItem>
          <MenuItem onClick={() => { setTransactionFilter('expense'); setFilterAnchorEl(null); }}>
            Expenses Only
          </MenuItem>
          <Divider />
          <MenuItem onClick={() => { setSortOrder('newest'); setFilterAnchorEl(null); }}>
            Sort by Newest
          </MenuItem>
          <MenuItem onClick={() => { setSortOrder('oldest'); setFilterAnchorEl(null); }}>
            Sort by Oldest
          </MenuItem>
          <MenuItem onClick={() => { setSortOrder('highest'); setFilterAnchorEl(null); }}>
            Sort by Highest Amount
          </MenuItem>
          <MenuItem onClick={() => { setSortOrder('lowest'); setFilterAnchorEl(null); }}>
            Sort by Lowest Amount
          </MenuItem>
        </Menu>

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
