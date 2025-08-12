import React, { useState } from 'react';
import { 
  AppBar, 
  Toolbar, 
  Typography, 
  Button, 
  IconButton, 
  Avatar, 
  Menu, 
  MenuItem, 
  Box,
  Badge,
  Chip,
  useMediaQuery,
  useTheme
} from '@mui/material';
import { 
  Notifications as NotificationsIcon,
  DarkMode,
  LightMode,
  Security,
  Payment,
  Dashboard as DashboardIcon,
  Menu as MenuIcon
} from '@mui/icons-material';
import { useNavigate, useLocation } from 'react-router-dom';
import { motion } from 'framer-motion';
import { useAppContext } from '../App';

const Header = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('sm'));
  const { user, setUser, setAuthModalOpen, darkMode, setDarkMode, mobileFrameMode } = useAppContext();
  
  const [anchorEl, setAnchorEl] = useState(null);
  const [notificationAnchor, setNotificationAnchor] = useState(null);

  const handleProfileMenuOpen = (event) => {
    setAnchorEl(event.currentTarget);
  };

  const handleProfileMenuClose = () => {
    setAnchorEl(null);
  };

  const handleNotificationOpen = (event) => {
    setNotificationAnchor(event.currentTarget);
  };

  const handleNotificationClose = () => {
    setNotificationAnchor(null);
  };

  const handleLogout = () => {
    setUser(null);
    handleProfileMenuClose();
    navigate('/');
  };

  const navItems = [
    { label: 'Dashboard', path: '/', icon: <DashboardIcon /> },
    { label: 'Payment', path: '/payment', icon: <Payment /> },
    { label: 'Fraud Analytics', path: '/fraud-analytics', icon: <Security /> }
  ];

  return (
    <AppBar 
      position="sticky" 
      elevation={0}
      sx={{ 
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        backdropFilter: 'blur(10px)'
      }}
    >
      <Toolbar sx={{ 
        justifyContent: 'space-between',
        minHeight: { xs: 56, sm: 64 },
        px: { xs: 1, sm: 3 }
      }}>
        {/* Logo and Brand */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5 }}
        >
          <Box sx={{ display: 'flex', alignItems: 'center', cursor: 'pointer' }} onClick={() => navigate('/')}>
            <Security sx={{ 
              mr: { xs: 0.5, sm: 1 }, 
              fontSize: { xs: 24, sm: 28 }, 
              color: 'white' 
            }} />
            <Typography 
              variant="h6" 
              component="div" 
              sx={{ 
                fontWeight: 'bold', 
                color: 'white',
                fontSize: { xs: '1.1rem', sm: '1.25rem' },
                display: { xs: isMobile && mobileFrameMode ? 'none' : 'block', sm: 'block' }
              }}
            >
              QRYPT
            </Typography>
            <Chip 
              label="DEMO" 
              size="small" 
              sx={{ 
                ml: { xs: 0.5, sm: 1 }, 
                backgroundColor: 'rgba(255,255,255,0.2)', 
                color: 'white',
                fontSize: { xs: '0.6rem', sm: '0.7rem' },
                height: { xs: 18, sm: 20 },
                display: { xs: isMobile && mobileFrameMode ? 'none' : 'flex', sm: 'flex' }
              }} 
            />
          </Box>
        </motion.div>

        {/* Navigation Items - Hide on mobile, show icons only */}
        <Box sx={{ 
          display: { xs: 'none', md: 'flex' }, 
          gap: 1 
        }}>
          {navItems.map((item, index) => (
            <motion.div
              key={item.path}
              initial={{ opacity: 0, y: -20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: index * 0.1 }}
            >
              <Button
                color="inherit"
                startIcon={item.icon}
                onClick={() => navigate(item.path)}
                sx={{
                  color: 'white',
                  backgroundColor: location.pathname === item.path ? 'rgba(255,255,255,0.2)' : 'transparent',
                  '&:hover': {
                    backgroundColor: 'rgba(255,255,255,0.1)'
                  },
                  borderRadius: 2,
                  px: 2
                }}
              >
                {item.label}
              </Button>
            </motion.div>
          ))}
        </Box>

        {/* Mobile Navigation - Icons only */}
        <Box sx={{ 
          display: { xs: 'flex', md: 'none' }, 
          gap: 0.5 
        }}>
          {navItems.map((item, index) => (
            <IconButton
              key={item.path}
              color="inherit"
              onClick={() => navigate(item.path)}
              sx={{
                color: 'white',
                backgroundColor: location.pathname === item.path ? 'rgba(255,255,255,0.2)' : 'transparent',
                '&:hover': {
                  backgroundColor: 'rgba(255,255,255,0.1)'
                },
                p: 1
              }}
            >
              {item.icon}
            </IconButton>
          ))}
        </Box>

        {/* Right side controls */}
        <Box sx={{ 
          display: 'flex', 
          alignItems: 'center', 
          gap: { xs: 0.5, sm: 1 } 
        }}>
          {/* Dark Mode Toggle - Hide on small mobile frame */}
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.5, delay: 0.3 }}
            style={{ 
              display: isMobile && mobileFrameMode ? 'none' : 'block' 
            }}
          >
            <IconButton 
              color="inherit" 
              onClick={() => setDarkMode(!darkMode)}
              sx={{ 
                color: 'white',
                p: { xs: 0.5, sm: 1 }
              }}
            >
              {darkMode ? <LightMode /> : <DarkMode />}
            </IconButton>
          </motion.div>

          {/* Notifications - Hide on small mobile frame */}
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.5, delay: 0.4 }}
            style={{ 
              display: isMobile && mobileFrameMode ? 'none' : 'block' 
            }}
          >
            <IconButton 
              color="inherit" 
              onClick={handleNotificationOpen}
              sx={{ 
                color: 'white',
                p: { xs: 0.5, sm: 1 }
              }}
            >
              <Badge badgeContent={0} color="error">
                <NotificationsIcon />
              </Badge>
            </IconButton>
          </motion.div>

          {/* User Menu */}
          <motion.div
            initial={{ opacity: 0, scale: 0 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.5, delay: 0.5 }}
          >
            {user ? (
              <IconButton onClick={handleProfileMenuOpen} sx={{ color: 'white' }}>
                <Avatar sx={{ width: 32, height: 32 }}>
                  {user.name?.[0] || 'Q'}
                </Avatar>
              </IconButton>
            ) : (
              <Button 
                color="inherit" 
                variant="outlined"
                onClick={() => setAuthModalOpen(true)}
                sx={{ 
                  color: 'white', 
                  borderColor: 'white',
                  '&:hover': {
                    borderColor: 'white',
                    backgroundColor: 'rgba(255,255,255,0.1)'
                  }
                }}
              >
                Sign In
              </Button>
            )}
          </motion.div>
        </Box>

        {/* Profile Menu */}
        <Menu
          anchorEl={anchorEl}
          open={Boolean(anchorEl)}
          onClose={handleProfileMenuClose}
          anchorOrigin={{ vertical: 'bottom', horizontal: 'right' }}
          transformOrigin={{ vertical: 'top', horizontal: 'right' }}
        >
          <MenuItem onClick={handleProfileMenuClose}>Profile</MenuItem>
          <MenuItem onClick={handleProfileMenuClose}>Settings</MenuItem>
          <MenuItem onClick={handleLogout}>Logout</MenuItem>
        </Menu>

        {/* Notifications Menu */}
        <Menu
          anchorEl={notificationAnchor}
          open={Boolean(notificationAnchor)}
          onClose={handleNotificationClose}
          anchorOrigin={{ vertical: 'bottom', horizontal: 'right' }}
          transformOrigin={{ vertical: 'top', horizontal: 'right' }}
        >
          <MenuItem onClick={handleNotificationClose}>
            <Typography variant="body2" color="text.secondary">
              No new notifications
            </Typography>
          </MenuItem>
        </Menu>
      </Toolbar>
    </AppBar>
  );
};

export default Header;
