import React, { useState, createContext, useContext } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import { CssBaseline, Box } from '@mui/material';
import { motion, AnimatePresence } from 'framer-motion';
import './App.css';

// Components
import Header from './components/Header';
import Dashboard from './components/Dashboard';
import PaymentForm from './components/PaymentForm';
import FraudAnalytics from './components/FraudAnalytics';
import AuthModal from './components/AuthModal';
import QLoader from './components/QLoader';
import MobileFrame from './components/MobileFrame';

// Create theme context (reserved for future use)

// Custom theme
const theme = createTheme({
  palette: {
    mode: 'light',
    primary: {
      main: '#2196f3',
      dark: '#1976d2',
      light: '#64b5f6'
    },
    secondary: {
      main: '#f50057',
      dark: '#c51162',
      light: '#ff5983'
    },
    background: {
      default: '#f5f5f5',
      paper: '#ffffff'
    },
    success: {
      main: '#4caf50'
    },
    warning: {
      main: '#ff9800'
    },
    error: {
      main: '#f44336'
    }
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
    h4: {
      fontWeight: 600
    },
    h5: {
      fontWeight: 600
    },
    h6: {
      fontWeight: 600
    }
  },
  components: {
    MuiCard: {
      styleOverrides: {
        root: {
          boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',
          borderRadius: '12px'
        }
      }
    },
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: '8px',
          textTransform: 'none',
          fontWeight: 600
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

function App() {
  const [user, setUser] = useState(null);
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

  const MainApp = () => (
    <AppContext.Provider value={appContextValue}>
      <ThemeProvider theme={theme}>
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
                  <Route 
                    path="/fraud-analytics" 
                    element={
                      <motion.div
                        initial="initial"
                        animate="in"
                        exit="out"
                        variants={pageVariants}
                        transition={pageTransition}
                      >
                        {user ? <FraudAnalytics /> : (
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
                              Sign in to view analytics.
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
  );

  return mobileFrameMode ? (
    <MobileFrame device="iphone">
      <MainApp />
    </MobileFrame>
  ) : (
    <MainApp />
  );
}

export default App;
