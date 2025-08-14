/**
 * QRYPT Frontend Application - React Main App
 * 
 * Main React application component for the QRYPT fintech platform.
 * 
 * Features:
 * - Material-UI theming with dark/light mode support
 * - Context API for global state management
 * - React Router for navigation
 * - Authentication system integration
 * - Real-time dashboard components
 * - Mobile-responsive design
 * 
 * @author QRYPT Development Team
 * @version 1.0.0
 */

import React, { useState, createContext, useContext } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import { CssBaseline, Box } from '@mui/material';
import { motion, AnimatePresence } from 'framer-motion';
import './App.css';

// Import essential components only
import Header from './components/Header';
import Dashboard from './components/Dashboard';
import PaymentForm from './components/PaymentForm';
import AuthModal from './components/AuthModal';
import QLoader from './components/QLoader';
import MobileFrame from './components/MobileFrame';

// Dynamic theme configuration for dark/light mode switching
const createAppTheme = (darkMode) => createTheme({
  palette: {
    mode: darkMode ? 'dark' : 'light',
    primary: {
      main: darkMode ? '#a259ff' : '#7f53ff', // Purple primary color
      dark: darkMode ? '#7f53ff' : '#5f39cc',
      light: darkMode ? '#c284ff' : '#9966ff'
    },
    secondary: {
      main: darkMode ? '#5fd6be' : '#00c896', // Teal secondary color
      dark: darkMode ? '#4db5a0' : '#00a67c',
      light: darkMode ? '#7fe0cc' : '#33d1a8'
    },
    background: {
      default: darkMode ? '#18192b' : '#f7f8fa',
      paper: darkMode ? '#23244a' : '#ffffff'
    },
    text: {
      primary: darkMode ? '#eaeaea' : '#222222',
      secondary: darkMode ? '#bdbdbd' : '#555555'
    },
    success: {
      main: darkMode ? '#5fd6be' : '#00c896'
    },
    warning: {
      main: darkMode ? '#ffb74d' : '#ff9800'
    },
    error: {
      main: darkMode ? '#ff6b6b' : '#f44336'
    }
  },
  typography: {
    fontFamily: ['"Inter"', '"Poppins"', '"SF Pro Display"', '"Roboto"', 'sans-serif'].join(','),
    fontWeightLight: 300,
    fontWeightRegular: 400,
    fontWeightMedium: 500,
    fontWeightBold: 700,
    h4: {
      fontWeight: 700,
      letterSpacing: '-0.02em'
    },
    h5: {
      fontWeight: 600,
      letterSpacing: '-0.01em'
    },
    h6: {
      fontWeight: 600,
      letterSpacing: '-0.01em'
    },
    button: {
      fontWeight: 600,
      textTransform: 'none'
    }
  },
  shape: {
    borderRadius: 16
  },
  spacing: 8,
  components: {
    MuiCard: {
      styleOverrides: {
        root: {
          boxShadow: darkMode 
            ? '0 8px 32px rgba(80,40,180,0.12), 0 4px 16px rgba(0,0,0,0.08)'
            : '0 8px 32px rgba(80,40,180,0.08), 0 4px 16px rgba(0,0,0,0.04)',
          borderRadius: 20,
          backdropFilter: 'blur(8px)',
          border: darkMode ? '1px solid rgba(255,255,255,0.08)' : '1px solid rgba(0,0,0,0.04)'
        }
      }
    },
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 32,
          textTransform: 'none',
          fontWeight: 600,
          padding: '12px 24px',
          transition: 'all 0.2s cubic-bezier(0.4, 0, 0.2, 1)',
          '&:hover': {
            transform: 'scale(1.02)',
            boxShadow: darkMode 
              ? '0 4px 16px rgba(162,89,255,0.3)'
              : '0 4px 16px rgba(127,83,255,0.2)'
          }
        },
        contained: {
          background: darkMode 
            ? 'linear-gradient(135deg, #a259ff 0%, #5fd6be 100%)'
            : 'linear-gradient(135deg, #7f53ff 0%, #5fd6be 100%)',
          boxShadow: '0 4px 16px rgba(127,83,255,0.2)'
        }
      }
    },
    MuiAppBar: {
      styleOverrides: {
        root: {
          background: darkMode
            ? 'linear-gradient(135deg, #6a4cff 0%, #a259ff 100%)'
            : 'linear-gradient(135deg, #7f53ff 0%, #5fd6be 100%)',
          boxShadow: '0 4px 16px rgba(80,40,180,0.12)',
          backdropFilter: 'blur(12px)'
        }
      }
    }
  }
});

// App Context
const AppContext = createContext();

export const useAppContext = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useAppContext must be used within AppProvider');
  }
  return context;
};

// User Context for better user data management
const UserContext = createContext();

export const useUserContext = () => {
  const context = useContext(UserContext);
  if (!context) {
    throw new Error('useUserContext must be used within UserProvider');
  }
  return context;
};

function App() {
  const [user, setUser] = useState({
    name: "Kwame",
    accountNumber: "ACC-GH-001234",
    email: "kwame@example.com",
    phone: "+233-24-123-4567",
    balance: 5420.75,
    currency: "GHS"
  });
  const [authModalOpen, setAuthModalOpen] = useState(false);
  const [notifications, setNotifications] = useState([]);
  const [darkMode, setDarkMode] = useState(false);
  const [mobileFrameMode, setMobileFrameMode] = useState(() => {
    // Check URL parameter for mobile frame mode
    const urlParams = new URLSearchParams(window.location.search);
    return urlParams.get('mobile') === 'true';
  });

  const appContextValue = {
    user,
    setUser,
    authModalOpen,
    setAuthModalOpen,
    notifications,
    setNotifications,
    darkMode,
    setDarkMode,
    mobileFrameMode,
    setMobileFrameMode
  };

  const userContextValue = {
    user,
    setUser,
    updateBalance: (newBalance) => {
      setUser(prev => ({ ...prev, balance: newBalance }));
    },
    updateUserInfo: (newInfo) => {
      setUser(prev => ({ ...prev, ...newInfo }));
    }
  };

  const pageVariants = {
    initial: { opacity: 0, y: 20 },
    in: { opacity: 1, y: 0 },
    out: { opacity: 0, y: -20 }
  };

  const pageTransition = {
    type: 'tween',
    ease: 'anticipate',
    duration: 0.3
  };

  const MainApp = () => {
    // Create theme based on current dark mode state
    const currentTheme = createAppTheme(darkMode);
    
    return (
    <UserContext.Provider value={userContextValue}>
      <AppContext.Provider value={appContextValue}>
        <ThemeProvider theme={currentTheme}>
          <CssBaseline />
          <Router>
          <Box 
            className={`App ${mobileFrameMode ? 'mobile-frame-mode' : ''}`} 
            sx={{ minHeight: '100vh', backgroundColor: 'background.default' }}
          >
            <Header />
            <Box component="main" sx={{ pt: { xs: 1, sm: 2 } }}>
              <AnimatePresence mode="wait">
                <Routes>
                  <Route 
                    path="/" 
                    element={
                      <motion.div
                        initial="initial"
                        animate="in"
                        exit="out"
                        variants={pageVariants}
                        transition={pageTransition}
                      >
                        {user ? <Dashboard /> : (
                          <Box sx={{ 
                            display: 'flex', 
                            flexDirection: 'column', 
                            alignItems: 'center', 
                            justifyContent: 'center', 
                            py: { xs: 4, sm: 8 }, 
                            gap: 2,
                            px: { xs: 2, sm: 0 }
                          }}>
                            <QLoader size={48} />
                            <Box sx={{ fontSize: { xs: '0.875rem', sm: '1rem' } }}>
                              Welcome to QRYPT — please sign in to continue.
                            </Box>
                          </Box>
                        )}
                      </motion.div>
                    } 
                  />
                  <Route 
                    path="/payment" 
                    element={
                      <motion.div
                        initial="initial"
                        animate="in"
                        exit="out"
                        variants={pageVariants}
                        transition={pageTransition}
                      >
                        {user ? <PaymentForm /> : (
                          <Box sx={{ 
                            display: 'flex', 
                            flexDirection: 'column', 
                            alignItems: 'center', 
                            justifyContent: 'center', 
                            py: { xs: 4, sm: 8 }, 
                            gap: 2,
                            px: { xs: 2, sm: 0 }
                          }}>
                            <QLoader size={48} />
                            <Box sx={{ fontSize: { xs: '0.875rem', sm: '1rem' } }}>
                              Sign in to access payments.
                            </Box>
                          </Box>
                        )}
                      </motion.div>
                    } 
                  />
                </Routes>
              </AnimatePresence>
            </Box>
            <AuthModal />
          </Box>
        </Router>
      </ThemeProvider>
    </AppContext.Provider>
    </UserContext.Provider>
    );
  };

  return mobileFrameMode ? (
    <MobileFrame device="iphone">
      <MainApp />
    </MobileFrame>
  ) : (
    <MainApp />
  );
}

export default App;
