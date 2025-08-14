import React, { useState } from 'react';
import {
  Dialog,
  DialogTitle,
  DialogContent,
  TextField,
  Button,
  Box,
  Tab,
  Tabs,
  Typography,
  Alert,
  InputAdornment,
  IconButton,
  Divider
} from '@mui/material';
import {
  Visibility,
  VisibilityOff,
  Email,
  Lock,
  Person,
  Google,
  GitHub
} from '@mui/icons-material';
import { motion, AnimatePresence } from 'framer-motion';
import { useForm } from 'react-hook-form';
import { useAppContext } from '../App';
import axios from 'axios';
import QLoader from './QLoader';

const AuthModal = () => {
  const { authModalOpen, setAuthModalOpen, setUser } = useAppContext();
  const [tabValue, setTabValue] = useState(0);
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const { register, handleSubmit, formState: { errors }, reset, setValue } = useForm();

  const handleClose = () => {
    setAuthModalOpen(false);
    setError('');
    reset();
  };

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
    setError('');
    reset();
  };

  const onSubmit = async (data) => {
    setLoading(true);
    setError('');

    try {
      const endpoint = tabValue === 0 ? '/api/auth/login' : '/api/auth/register';
      const response = await axios.post(`${process.env.REACT_APP_API_URL}${endpoint}`, data);
      
      if (response.data.token) {
        localStorage.setItem('token', response.data.token);
        setUser(response.data.user);
        handleClose();
      }
    } catch (error) {
  setError(error.response?.data?.message || 'Authentication failed');
    } finally {
      setLoading(false);
    }
  };

  const fillDemo = () => {
    setTabValue(0);
    setValue('email', 'kwame@qrypt.ai');
    setValue('password', 'Qrypt123!');
  };

  const handleSocialAuth = (provider) => {
    // Mock social authentication
    const mockUser = {
      id: Date.now(),
      name: `${provider} User`,
      email: `user@${provider.toLowerCase()}.com`
    };
    setUser(mockUser);
    handleClose();
  };

  return (
    <Dialog 
      open={authModalOpen} 
      onClose={handleClose}
      maxWidth="sm"
      fullWidth
      PaperProps={{
        sx: {
          borderRadius: 3,
          overflow: 'hidden'
        }
      }}
    >
      <DialogTitle sx={{ pb: 1 }}>
        <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
          <Tabs value={tabValue} onChange={handleTabChange} centered>
            <Tab label="Sign In" />
            <Tab label="Sign Up" />
          </Tabs>
        </Box>
      </DialogTitle>

      <DialogContent sx={{ pt: 3 }}>
        <AnimatePresence mode="wait">
          <motion.div
            key={tabValue}
            initial={{ opacity: 0, x: tabValue === 0 ? -20 : 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: tabValue === 0 ? 20 : -20 }}
            transition={{ duration: 0.3 }}
          >
            <Box component="form" onSubmit={handleSubmit(onSubmit)} noValidate>
              {error && (
                <Alert severity="error" sx={{ mb: 2 }}>
                  {error}
                </Alert>
              )}

              {tabValue === 1 && (
                <TextField
                  fullWidth
                  label="Full Name"
                  margin="normal"
                  {...register('name', { 
                    required: 'Name is required',
                    minLength: { value: 2, message: 'Name must be at least 2 characters' }
                  })}
                  error={!!errors.name}
                  helperText={errors.name?.message}
                  InputProps={{
                    startAdornment: (
                      <InputAdornment position="start">
                        <Person color="action" />
                      </InputAdornment>
                    ),
                  }}
                />
              )}

              <TextField
                fullWidth
                label="Email"
                type="email"
                margin="normal"
                {...register('email', { 
                  required: 'Email is required',
                  pattern: {
                    value: /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i,
                    message: 'Invalid email address'
                  }
                })}
                error={!!errors.email}
                helperText={errors.email?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <Email color="action" />
                    </InputAdornment>
                  ),
                }}
              />

              <TextField
                fullWidth
                label="Password"
                type={showPassword ? 'text' : 'password'}
                margin="normal"
                {...register('password', { 
                  required: 'Password is required',
                  minLength: { value: 6, message: 'Password must be at least 6 characters' }
                })}
                error={!!errors.password}
                helperText={errors.password?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <Lock color="action" />
                    </InputAdornment>
                  ),
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton
                        onClick={() => setShowPassword(!showPassword)}
                        edge="end"
                      >
                        {showPassword ? <VisibilityOff /> : <Visibility />}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
              />

              <Button
                type="submit"
                fullWidth
                variant="contained"
                size="large"
                disabled={loading}
                sx={{ 
                  mt: 3, 
                  mb: 2,
                  borderRadius: 2,
                  background: 'linear-gradient(135deg, #6a6cff 0%, #9b8cff 100%)'
                }}
                startIcon={loading ? <QLoader size={18} color="#fff" duration={1.2} text="" /> : null}
              >
                {loading ? 'Signing in…' : (tabValue === 0 ? 'Sign In to QRYPT' : 'Create QRYPT Account')}
              </Button>

              {tabValue === 0 && (
                <Button
                  fullWidth
                  variant="text"
                  onClick={fillDemo}
                  sx={{ mb: 1 }}
                >
                  Use demo account (kwame@qrypt.ai)
                </Button>
              )}

              <Divider sx={{ my: 2 }}>
                <Typography variant="body2" color="text.secondary">
                  or continue with
                </Typography>
              </Divider>

              <Box sx={{ display: 'flex', gap: 1 }}>
                <Button
                  variant="outlined"
                  fullWidth
                  startIcon={<Google />}
                  onClick={() => handleSocialAuth('Google')}
                  sx={{ borderRadius: 2 }}
                >
                  Google
                </Button>
                <Button
                  variant="outlined"
                  fullWidth
                  startIcon={<GitHub />}
                  onClick={() => handleSocialAuth('GitHub')}
                  sx={{ borderRadius: 2 }}
                >
                  GitHub
                </Button>
              </Box>

              {tabValue === 0 && (
                <Box sx={{ textAlign: 'center', mt: 2 }}>
                  <Button variant="text" size="small">
                    Forgot Password?
                  </Button>
                </Box>
              )}
            </Box>
          </motion.div>
        </AnimatePresence>
      </DialogContent>
    </Dialog>
  );
};

export default AuthModal;
