import React, { useState } from 'react';
import {
  Card,
  CardContent,
  Typography,
  TextField,
  Button,
  Box,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Alert,
  AlertTitle,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Chip,
  Avatar,
  Divider
} from '@mui/material';
import {
  Send,
  Warning,
  Security,
  PhoneAndroid,
  CreditCard,
  AccountBalance
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const SendMoney = () => {
  const [formData, setFormData] = useState({
    amount: '',
    recipient: '',
    description: '',
    paymentMethod: ''
  });
  const [fraudAlert, setFraudAlert] = useState(null);
  const [isProcessing, setIsProcessing] = useState(false);
  const [showConfirmation, setShowConfirmation] = useState(false);

  // Mock payment methods
  const paymentMethods = [
    {
      id: 'mtn-momo',
      name: 'MTN Mobile Money',
      number: '+233 24 555 0123',
      balance: 1240.50,
      icon: <PhoneAndroid />,
      color: '#ffd600'
    },
    {
      id: 'visa-card',
      name: 'GCB Visa Card',
      number: '****1047',
      balance: 2850.00,
      icon: <CreditCard />,
      color: '#1976d2'
    },
    {
      id: 'vodafone-cash',
      name: 'Vodafone Cash',
      number: '+233 50 888 9876',
      balance: 440.00,
      icon: <PhoneAndroid />,
      color: '#e53935'
    }
  ];

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-GH', {
      style: 'currency',
      currency: 'GHS',
      minimumFractionDigits: 2
    }).format(amount);
  };

  const checkForFraud = (amount, recipient, method) => {
    const numAmount = parseFloat(amount);
    
    // Demo fraud scenarios
    if (numAmount >= 10000) {
      return {
        level: 'critical',
        title: '🚨 High-Risk Transaction Detected',
        message: `Transaction amount of ${formatCurrency(numAmount)} exceeds our security threshold of ${formatCurrency(10000)}. This transaction requires additional verification.`,
        action: 'blocked'
      };
    }
    
    if (numAmount >= 5000) {
      return {
        level: 'high',
        title: '⚠️ Large Transaction Warning',
        message: `This ${formatCurrency(numAmount)} transaction is larger than your usual spending pattern. Please verify this is authorized.`,
        action: 'review'
      };
    }

    // Check for unusual time (demo: simulate night transaction)
    const currentHour = new Date().getHours();
    if (currentHour >= 23 || currentHour <= 5) {
      return {
        level: 'medium',
        title: '🌙 Unusual Time Alert',
        message: 'Transaction initiated outside normal business hours. Enhanced security checks will be applied.',
        action: 'warning'
      };
    }

    // Check for rapid transactions (simulate velocity check)
    const lastTransaction = localStorage.getItem('lastTransactionTime');
    const now = Date.now();
    if (lastTransaction && (now - parseInt(lastTransaction)) < 120000) { // Less than 2 minutes
      return {
        level: 'medium',
        title: '⚡ Velocity Check Alert',
        message: 'Multiple transactions detected within a short time frame. Please confirm this transaction.',
        action: 'warning'
      };
    }

    return null;
  };

  const handleInputChange = (field, value) => {
    setFormData(prev => ({ ...prev, [field]: value }));
    
    // Real-time fraud checking for amount
    if (field === 'amount' && value) {
      const alert = checkForFraud(value, formData.recipient, formData.paymentMethod);
      setFraudAlert(alert);
    }
  };

  const handleSubmit = () => {
    const alert = checkForFraud(formData.amount, formData.recipient, formData.paymentMethod);
    
    if (alert && alert.action === 'blocked') {
      setFraudAlert(alert);
      return;
    }

    if (alert && alert.action === 'review') {
      setFraudAlert(alert);
      setShowConfirmation(true);
      return;
    }

    processTransaction();
  };

  const processTransaction = () => {
    setIsProcessing(true);
    localStorage.setItem('lastTransactionTime', Date.now().toString());
    
    // Simulate transaction processing
    setTimeout(() => {
      setIsProcessing(false);
      setShowConfirmation(false);
      setFraudAlert({
        level: 'success',
        title: '✅ Transaction Successful',
        message: `${formatCurrency(formData.amount)} has been sent successfully to ${formData.recipient}.`,
        action: 'success'
      });
      
      // Reset form after success
      setTimeout(() => {
        setFormData({
          amount: '',
          recipient: '',
          description: '',
          paymentMethod: ''
        });
        setFraudAlert(null);
      }, 3000);
    }, 2000);
  };

  const selectedMethod = paymentMethods.find(method => method.id === formData.paymentMethod);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <Card sx={{ maxWidth: 600, mx: 'auto' }}>
        <CardContent sx={{ p: 3 }}>
          <Box display="flex" alignItems="center" mb={3}>
            <Avatar sx={{ bgcolor: 'primary.main', mr: 2 }}>
              <Send />
            </Avatar>
            <Typography variant="h5" fontWeight="bold">
              Send Money
            </Typography>
          </Box>

          {/* Fraud Alert */}
          {fraudAlert && (
            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              style={{ marginBottom: 24 }}
            >
              <Alert 
                severity={
                  fraudAlert.level === 'critical' ? 'error' :
                  fraudAlert.level === 'high' ? 'warning' :
                  fraudAlert.level === 'success' ? 'success' : 'info'
                }
                action={
                  fraudAlert.action === 'blocked' ? (
                    <Button color="inherit" size="small">
                      Contact Support
                    </Button>
                  ) : fraudAlert.action === 'review' ? (
                    <Button color="inherit" size="small" onClick={() => setShowConfirmation(true)}>
                      Continue
                    </Button>
                  ) : null
                }
              >
                <AlertTitle>{fraudAlert.title}</AlertTitle>
                {fraudAlert.message}
              </Alert>
            </motion.div>
          )}

          <Box component="form" sx={{ mt: 2 }}>
            {/* Payment Method Selection */}
            <FormControl fullWidth sx={{ mb: 3 }}>
              <InputLabel>Payment Method</InputLabel>
              <Select
                value={formData.paymentMethod}
                onChange={(e) => handleInputChange('paymentMethod', e.target.value)}
                label="Payment Method"
              >
                {paymentMethods.map((method) => (
                  <MenuItem key={method.id} value={method.id}>
                    <Box display="flex" alignItems="center" width="100%">
                      <Avatar sx={{ bgcolor: method.color, width: 32, height: 32, mr: 2 }}>
                        {method.icon}
                      </Avatar>
                      <Box flexGrow={1}>
                        <Typography variant="subtitle2">{method.name}</Typography>
                        <Typography variant="caption" color="text.secondary">
                          {method.number} • {formatCurrency(method.balance)}
                        </Typography>
                      </Box>
                    </Box>
                  </MenuItem>
                ))}
              </Select>
            </FormControl>

            {/* Recipient */}
            <TextField
              fullWidth
              label="Recipient"
              placeholder="Phone number, email, or account number"
              value={formData.recipient}
              onChange={(e) => handleInputChange('recipient', e.target.value)}
              sx={{ mb: 3 }}
            />

            {/* Amount */}
            <TextField
              fullWidth
              label="Amount (GHS)"
              type="number"
              placeholder="0.00"
              value={formData.amount}
              onChange={(e) => handleInputChange('amount', e.target.value)}
              sx={{ mb: 3 }}
              helperText={
                selectedMethod && formData.amount && parseFloat(formData.amount) > selectedMethod.balance
                  ? `Insufficient balance. Available: ${formatCurrency(selectedMethod.balance)}`
                  : ''
              }
              error={selectedMethod && formData.amount && parseFloat(formData.amount) > selectedMethod.balance}
            />

            {/* Description */}
            <TextField
              fullWidth
              label="Description (Optional)"
              placeholder="What's this payment for?"
              value={formData.description}
              onChange={(e) => handleInputChange('description', e.target.value)}
              sx={{ mb: 3 }}
            />

            {/* Transaction Summary */}
            {formData.amount && formData.recipient && selectedMethod && (
              <motion.div
                initial={{ opacity: 0, height: 0 }}
                animate={{ opacity: 1, height: 'auto' }}
              >
                <Card variant="outlined" sx={{ mb: 3, bgcolor: 'grey.50' }}>
                  <CardContent sx={{ py: 2 }}>
                    <Typography variant="subtitle2" color="text.secondary" gutterBottom>
                      Transaction Summary
                    </Typography>
                    <Box display="flex" justifyContent="space-between" mb={1}>
                      <Typography>Amount:</Typography>
                      <Typography fontWeight="bold">{formatCurrency(formData.amount)}</Typography>
                    </Box>
                    <Box display="flex" justifyContent="space-between" mb={1}>
                      <Typography>Fee:</Typography>
                      <Typography>GHS 0.00</Typography>
                    </Box>
                    <Divider sx={{ my: 1 }} />
                    <Box display="flex" justifyContent="space-between">
                      <Typography fontWeight="bold">Total:</Typography>
                      <Typography fontWeight="bold">{formatCurrency(formData.amount)}</Typography>
                    </Box>
                  </CardContent>
                </Card>
              </motion.div>
            )}

            {/* Send Button */}
            <Button
              fullWidth
              variant="contained"
              size="large"
              onClick={handleSubmit}
              disabled={
                !formData.amount || 
                !formData.recipient || 
                !formData.paymentMethod || 
                isProcessing ||
                (fraudAlert && fraudAlert.action === 'blocked') ||
                (selectedMethod && parseFloat(formData.amount) > selectedMethod.balance)
              }
              sx={{ py: 1.5 }}
            >
              {isProcessing ? 'Processing...' : `Send ${formData.amount ? formatCurrency(formData.amount) : 'Money'}`}
            </Button>

            {/* Security Notice */}
            <Box display="flex" alignItems="center" justifyContent="center" mt={2}>
              <Security fontSize="small" sx={{ mr: 1, color: 'text.secondary' }} />
              <Typography variant="caption" color="text.secondary">
                Protected by AI fraud detection and quantum encryption
              </Typography>
            </Box>
          </Box>
        </CardContent>
      </Card>

      {/* Confirmation Dialog for High-Risk Transactions */}
      <Dialog open={showConfirmation} onClose={() => setShowConfirmation(false)} maxWidth="sm" fullWidth>
        <DialogTitle>
          <Box display="flex" alignItems="center">
            <Warning color="warning" sx={{ mr: 2 }} />
            Confirm High-Value Transaction
          </Box>
        </DialogTitle>
        <DialogContent>
          <Typography variant="body1" sx={{ mb: 2 }}>
            You're about to send <strong>{formatCurrency(formData.amount)}</strong> to <strong>{formData.recipient}</strong>.
          </Typography>
          <Typography variant="body2" color="text.secondary">
            This amount is higher than your usual transactions. Please confirm that you authorize this payment.
          </Typography>
          
          {selectedMethod && (
            <Box sx={{ mt: 2, p: 2, bgcolor: 'grey.50', borderRadius: 1 }}>
              <Typography variant="subtitle2" gutterBottom>Payment Method:</Typography>
              <Box display="flex" alignItems="center">
                <Avatar sx={{ bgcolor: selectedMethod.color, width: 32, height: 32, mr: 2 }}>
                  {selectedMethod.icon}
                </Avatar>
                <Box>
                  <Typography variant="body2">{selectedMethod.name}</Typography>
                  <Typography variant="caption" color="text.secondary">
                    {selectedMethod.number}
                  </Typography>
                </Box>
              </Box>
            </Box>
          )}
        </DialogContent>
        <DialogActions sx={{ p: 3 }}>
          <Button onClick={() => setShowConfirmation(false)}>
            Cancel
          </Button>
          <Button 
            variant="contained" 
            onClick={processTransaction}
            disabled={isProcessing}
          >
            {isProcessing ? 'Processing...' : 'Confirm & Send'}
          </Button>
        </DialogActions>
      </Dialog>
    </motion.div>
  );
};

export default SendMoney;