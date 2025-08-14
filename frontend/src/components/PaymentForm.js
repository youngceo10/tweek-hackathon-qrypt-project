import React, { useState } from 'react';
import {
  Container,
  Card,
  CardContent,
  TextField,
  Button,
  Typography,
  Box,
  Grid,
  Alert,
  LinearProgress,
  Paper,
  Chip,
  Stepper,
  Step,
  StepLabel,
  InputAdornment,
  Avatar
} from '@mui/material';
import {
  CreditCard,
  Security,
  AttachMoney,
  CheckCircle,
  Lock,
  Payment as PaymentIcon
} from '@mui/icons-material';
import { motion, AnimatePresence } from 'framer-motion';
import { useForm } from 'react-hook-form';
import axios from 'axios';

const PaymentForm = () => {
  const [activeStep, setActiveStep] = useState(0);
  const [isProcessing, setIsProcessing] = useState(false);
  const [result, setResult] = useState(null);
  const [riskScore, setRiskScore] = useState(null);

  const { register, handleSubmit, formState: { errors }, watch, setValue } = useForm({
    defaultValues: {
      amount: '',
      cardNumber: '',
      expiryDate: '',
      cvv: '',
      merchantId: 'MERCHANT_001',
      description: '',
      currency: 'USD'
    }
  });

  const steps = ['Payment Details', 'Security Check', 'Confirmation'];

  const watchedAmount = watch('amount');
  const watchedCardNumber = watch('cardNumber');

  const formatCardNumber = (value) => {
    const v = value.replace(/\s+/g, '').replace(/[^0-9]/gi, '');
    const matches = v.match(/\d{4,16}/g);
    const match = (matches && matches[0]) || '';
    const parts = [];
    for (let i = 0, len = match.length; i < len; i += 4) {
      parts.push(match.substring(i, i + 4));
    }
    if (parts.length) {
      return parts.join(' ');
    } else {
      return v;
    }
  };

  const onSubmit = async (data) => {
    setIsProcessing(true);
    setResult(null);

    try {
      // Clean card number for API
      const cleanCardNumber = data.cardNumber.replace(/\s/g, '');
      
      const response = await axios.post(`${process.env.REACT_APP_API_URL}/api/payments/process`, {
        ...data,
        cardNumber: cleanCardNumber,
        amount: parseFloat(data.amount)
      });

      setResult(response.data);
      setRiskScore(response.data.payment?.riskScore || 0);
      setActiveStep(2);
    } catch (error) {
      setResult({
        success: false,
        message: error.response?.data?.message || 'Payment processing failed. Please try again.',
        error: error.message
      });
    } finally {
      setIsProcessing(false);
    }
  };

  const handleNext = () => {
    if (activeStep === 0) {
      // Validate payment details
      if (watchedAmount && watchedCardNumber) {
        setActiveStep(1);
      }
    } else if (activeStep === 1) {
      // Process payment
      handleSubmit(onSubmit)();
    }
  };

  const handleBack = () => {
    setActiveStep(activeStep - 1);
  };

  const getCardType = (number) => {
    const cleaned = number.replace(/\s/g, '');
    if (/^4/.test(cleaned)) return 'Visa';
    if (/^5[1-5]/.test(cleaned)) return 'Mastercard';
    if (/^3[47]/.test(cleaned)) return 'Amex';
    return 'Card';
  };

  const cardVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: { opacity: 1, y: 0 },
    exit: { opacity: 0, y: -20 }
  };

  return (
    <Container maxWidth="md" sx={{ py: { xs: 2, sm: 4 }, px: { xs: 1, sm: 3 } }}>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        {/* Header */}
        <Box sx={{ textAlign: 'center', mb: { xs: 2, sm: 4 } }}>
          <Typography 
            variant="h4" 
            fontWeight="bold" 
            gutterBottom
            sx={{ fontSize: { xs: '1.75rem', sm: '2.125rem' } }}
          >
            💳 Secure Payment Processing
          </Typography>
          <Typography 
            variant="body1" 
            color="text.secondary"
            sx={{ fontSize: { xs: '0.875rem', sm: '1rem' } }}
          >
            Process payments with advanced fraud detection and quantum security
          </Typography>
        </Box>

        {/* Stepper */}
        <Card elevation={0} sx={{ mb: { xs: 2, sm: 3 } }}>
          <CardContent sx={{ p: { xs: 2, sm: 3 } }}>
            <Stepper activeStep={activeStep} alternativeLabel>
              {steps.map((label, index) => (
                <Step key={label}>
                  <StepLabel 
                    sx={{
                      '& .MuiStepLabel-label': {
                        fontSize: { xs: '0.75rem', sm: '0.875rem' }
                      }
                    }}
                  >
                    {label}
                  </StepLabel>
                </Step>
              ))}
            </Stepper>
          </CardContent>
        </Card>

        <Grid container spacing={{ xs: 2, sm: 3 }}>
          {/* Payment Form */}
          <Grid item xs={12} md={8}>
            <Card elevation={0}>
              <CardContent sx={{ p: { xs: 2, sm: 3 } }}>
                <AnimatePresence mode="wait">
                  {activeStep === 0 && (
                    <motion.div
                      key="step0"
                      variants={cardVariants}
                      initial="hidden"
                      animate="visible"
                      exit="exit"
                    >
                      <Typography 
                        variant="h6" 
                        gutterBottom 
                        sx={{ 
                          display: 'flex', 
                          alignItems: 'center',
                          fontSize: { xs: '1.1rem', sm: '1.25rem' }
                        }}
                      >
                        <PaymentIcon sx={{ mr: 1, fontSize: { xs: '1.2rem', sm: '1.5rem' } }} />
                        Payment Details
                      </Typography>
                      
                      <Box component="form" sx={{ mt: { xs: 1, sm: 2 } }}>
                        <Grid container spacing={{ xs: 1.5, sm: 2 }}>
                          <Grid item xs={12}>
                            <TextField
                              fullWidth
                              label="Amount"
                              type="number"
                              {...register('amount', { 
                                required: 'Amount is required',
                                min: { value: 0.01, message: 'Amount must be greater than 0' }
                              })}
                              error={!!errors.amount}
                              helperText={errors.amount?.message}
                              InputProps={{
                                startAdornment: (
                                  <InputAdornment position="start">
                                    <AttachMoney />
                                  </InputAdornment>
                                ),
                              }}
                            />
                          </Grid>
                          
                          <Grid item xs={12}>
                            <TextField
                              fullWidth
                              label="Card Number"
                              {...register('cardNumber', { 
                                required: 'Card number is required',
                                minLength: { value: 19, message: 'Please enter a valid card number' }
                              })}
                              error={!!errors.cardNumber}
                              helperText={errors.cardNumber?.message}
                              onChange={(e) => {
                                const formatted = formatCardNumber(e.target.value);
                                setValue('cardNumber', formatted);
                              }}
                              InputProps={{
                                startAdornment: (
                                  <InputAdornment position="start">
                                    <CreditCard />
                                  </InputAdornment>
                                ),
                                endAdornment: watchedCardNumber && (
                                  <InputAdornment position="end">
                                    <Chip 
                                      label={getCardType(watchedCardNumber)} 
                                      size="small" 
                                      variant="outlined"
                                    />
                                  </InputAdornment>
                                )
                              }}
                            />
                          </Grid>
                          
                          <Grid item xs={6}>
                            <TextField
                              fullWidth
                              label="Expiry Date"
                              placeholder="MM/YY"
                              {...register('expiryDate', { 
                                required: 'Expiry date is required',
                                pattern: {
                                  value: /^(0[1-9]|1[0-2])\/\d{2}$/,
                                  message: 'Please enter MM/YY format'
                                }
                              })}
                              error={!!errors.expiryDate}
                              helperText={errors.expiryDate?.message}
                            />
                          </Grid>
                          
                          <Grid item xs={6}>
                            <TextField
                              fullWidth
                              label="CVV"
                              type="password"
                              {...register('cvv', { 
                                required: 'CVV is required',
                                minLength: { value: 3, message: 'CVV must be 3-4 digits' },
                                maxLength: { value: 4, message: 'CVV must be 3-4 digits' }
                              })}
                              error={!!errors.cvv}
                              helperText={errors.cvv?.message}
                              InputProps={{
                                startAdornment: (
                                  <InputAdornment position="start">
                                    <Security />
                                  </InputAdornment>
                                ),
                              }}
                            />
                          </Grid>
                          
                          <Grid item xs={12}>
                            <TextField
                              fullWidth
                              label="Description (Optional)"
                              multiline
                              rows={2}
                              {...register('description')}
                              placeholder="What is this payment for?"
                            />
                          </Grid>
                        </Grid>
                      </Box>
                    </motion.div>
                  )}

                  {activeStep === 1 && (
                    <motion.div
                      key="step1"
                      variants={cardVariants}
                      initial="hidden"
                      animate="visible"
                      exit="exit"
                    >
                      <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
                        <Security sx={{ mr: 1 }} />
                        Security Verification
                      </Typography>
                      
                      <Box sx={{ mt: 3 }}>
                        {isProcessing ? (
                          <Box sx={{ textAlign: 'center', py: 4 }}>
                            <LinearProgress sx={{ mb: 2 }} />
                            <Typography variant="body1">
                              Processing payment with quantum security...
                            </Typography>
                            <Typography variant="body2" color="text.secondary">
                              Analyzing transaction patterns and risk factors
                            </Typography>
                          </Box>
                        ) : (
                          <Box sx={{ textAlign: 'center', py: 4 }}>
                            <Avatar sx={{ mx: 'auto', mb: 2, bgcolor: 'primary.main', width: 64, height: 64 }}>
                              <Lock fontSize="large" />
                            </Avatar>
                            <Typography variant="h6" gutterBottom>
                              Ready for Security Check
                            </Typography>
                            <Typography variant="body2" color="text.secondary">
                              Click "Process Payment" to run fraud detection algorithms
                            </Typography>
                          </Box>
                        )}
                      </Box>
                    </motion.div>
                  )}

                  {activeStep === 2 && (
                    <motion.div
                      key="step2"
                      variants={cardVariants}
                      initial="hidden"
                      animate="visible"
                      exit="exit"
                    >
                      <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
                        <CheckCircle sx={{ mr: 1 }} />
                        Transaction Result
                      </Typography>
                      
                      {result && (
                        <Box sx={{ mt: 2 }}>
                          <Alert 
                            severity={result.success ? 'success' : 'error'}
                            sx={{ mb: 2 }}
                          >
                            {result.message}
                          </Alert>
                          
                          {result.payment && (
                            <Paper elevation={0} sx={{ p: 2, bgcolor: 'grey.50' }}>
                              <Grid container spacing={2}>
                                <Grid item xs={6}>
                                  <Typography variant="body2" color="text.secondary">
                                    Transaction ID
                                  </Typography>
                                  <Typography variant="body1" fontWeight="bold">
                                    {result.payment.id}
                                  </Typography>
                                </Grid>
                                <Grid item xs={6}>
                                  <Typography variant="body2" color="text.secondary">
                                    Risk Score
                                  </Typography>
                                  <Chip 
                                    label={`${(riskScore * 100).toFixed(1)}%`}
                                    color={riskScore > 0.7 ? 'error' : riskScore > 0.3 ? 'warning' : 'success'}
                                    sx={{ fontWeight: 'bold' }}
                                  />
                                </Grid>
                                <Grid item xs={6}>
                                  <Typography variant="body2" color="text.secondary">
                                    Amount
                                  </Typography>
                                  <Typography variant="body1" fontWeight="bold">
                                    ${result.payment.amount}
                                  </Typography>
                                </Grid>
                                <Grid item xs={6}>
                                  <Typography variant="body2" color="text.secondary">
                                    Status
                                  </Typography>
                                  <Chip 
                                    label={result.payment.status}
                                    color={result.payment.status === 'completed' ? 'success' : 'error'}
                                    variant="outlined"
                                  />
                                </Grid>
                              </Grid>
                            </Paper>
                          )}
                        </Box>
                      )}
                    </motion.div>
                  )}
                </AnimatePresence>

                {/* Navigation Buttons */}
                <Box sx={{ 
                  display: 'flex', 
                  justifyContent: 'space-between', 
                  mt: { xs: 3, sm: 4 },
                  gap: { xs: 1, sm: 2 }
                }}>
                  <Button
                    onClick={handleBack}
                    disabled={activeStep === 0}
                    variant="outlined"
                    sx={{ 
                      minWidth: { xs: 80, sm: 100 },
                      fontSize: { xs: '0.8rem', sm: '0.875rem' },
                      padding: { xs: '6px 12px', sm: '8px 16px' }
                    }}
                  >
                    Back
                  </Button>
                  
                  <Button
                    onClick={activeStep === 2 ? () => window.location.reload() : handleNext}
                    variant="contained"
                    disabled={isProcessing || (activeStep === 0 && (!watchedAmount || !watchedCardNumber))}
                    sx={{ 
                      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                      minWidth: { xs: 100, sm: 120 },
                      fontSize: { xs: '0.8rem', sm: '0.875rem' },
                      padding: { xs: '6px 12px', sm: '8px 16px' }
                    }}
                  >
                    {activeStep === 2 ? 'New Payment' : 
                     activeStep === 1 ? 'Process Payment' : 'Next'}
                  </Button>
                </Box>
              </CardContent>
            </Card>
          </Grid>

          {/* Info Panel */}
          <Grid item xs={12} md={4}>
            <Grid container spacing={2}>
              <Grid item xs={12} sm={6} md={12}>
                <Card elevation={0} sx={{ bgcolor: 'primary.main', color: 'white', height: 'fit-content' }}>
                  <CardContent sx={{ p: { xs: 2, sm: 3 } }}>
                    <Typography 
                      variant="h6" 
                      gutterBottom
                      sx={{ fontSize: { xs: '1rem', sm: '1.1rem', md: '1.25rem' } }}
                    >
                      🔐 Security Features
                    </Typography>
                    <Box sx={{ mt: { xs: 1.5, sm: 2 } }}>
                      {[
                        '256-bit SSL Encryption',
                        'Quantum-resistant Algorithms',
                        'Real-time Fraud Detection',
                        'PCI DSS Compliant',
                        'Machine Learning Risk Analysis'
                      ].map((feature, index) => (
                        <Box key={index} sx={{ 
                          display: 'flex', 
                          alignItems: 'center', 
                          mb: { xs: 0.8, sm: 1 }
                        }}>
                          <CheckCircle sx={{ 
                            mr: 1, 
                            fontSize: { xs: 14, sm: 16 }
                          }} />
                          <Typography 
                            variant="body2"
                            sx={{ fontSize: { xs: '0.75rem', sm: '0.8rem', md: '0.875rem' } }}
                          >
                            {feature}
                          </Typography>
                        </Box>
                      ))}
                    </Box>
                  </CardContent>
                </Card>
              </Grid>

              <Grid item xs={12} sm={6} md={12}>
                <Card elevation={0} sx={{ height: 'fit-content' }}>
                  <CardContent sx={{ p: { xs: 2, sm: 3 } }}>
                    <Typography 
                      variant="h6" 
                      gutterBottom
                      sx={{ fontSize: { xs: '1rem', sm: '1.1rem', md: '1.25rem' } }}
                    >
                      📊 Transaction Stats
                    </Typography>
                    <Box sx={{ mt: { xs: 1.5, sm: 2 } }}>
                      <Box sx={{ mb: { xs: 1.5, sm: 2 } }}>
                        <Typography 
                          variant="body2" 
                          color="text.secondary"
                          sx={{ fontSize: { xs: '0.75rem', sm: '0.8rem', md: '0.875rem' } }}
                        >
                          Success Rate
                        </Typography>
                        <LinearProgress 
                          variant="determinate" 
                          value={98.7} 
                          sx={{ mt: 1, height: { xs: 6, sm: 8 } }}
                        />
                        <Typography 
                          variant="caption"
                          sx={{ fontSize: { xs: '0.7rem', sm: '0.75rem' } }}
                        >
                          98.7%
                        </Typography>
                      </Box>
                      <Box sx={{ mb: 2 }}>
                        <Typography 
                          variant="body2" 
                          color="text.secondary"
                          sx={{ fontSize: { xs: '0.75rem', sm: '0.8rem', md: '0.875rem' } }}
                        >
                          Fraud Prevention
                        </Typography>
                        <LinearProgress 
                          variant="determinate" 
                          value={99.2} 
                          color="success"
                          sx={{ mt: 1, height: { xs: 6, sm: 8 } }}
                        />
                        <Typography 
                          variant="caption"
                          sx={{ fontSize: { xs: '0.7rem', sm: '0.75rem' } }}
                        >
                          99.2%
                        </Typography>
                      </Box>
                    </Box>
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          </Grid>
        </Grid>
      </motion.div>
    </Container>
  );
};

export default PaymentForm;
