/**
 * API Configuration     // Fraud Detection  
    FRAUD: {
      ANALYZE: '/api/fraud/detect', QRYPT Frontend
 * Centralized configuration for all backend API endpoints
 */

const API_CONFIG = {
  BASE_URL: process.env.REACT_APP_API_URL || 'http://localhost:5000',
  DASHBOARD_URL: process.env.REACT_APP_DASHBOARD_URL || 'http://localhost:8501',
  
  // API Endpoints
  ENDPOINTS: {
    // Authentication
    AUTH: {
      LOGIN: '/api/auth/login',
      REGISTER: '/api/auth/register',
      LOGOUT: '/api/auth/logout'
    },
    
    // Transactions
    TRANSACTION: {
      PROCESS: '/api/payments/process',
      BALANCE: '/api/balance',
      STATS: '/api/payments/stats',
      HISTORY: '/api/payments/history'
    },
    
    // Fraud Detection
    FRAUD: {
      ANALYZE: '/api/fraud/analyze',
      STATS: '/api/fraud/stats'
    },
    
    // Quantum Services
    QUANTUM: {
      KEY: '/api/quantum/key',
      STATS: '/api/quantum/stats'
    },
    
    // USSD
    USSD: {
      START: '/api/ussd/start',
      INPUT: '/api/ussd/input'
    },
    
    // Health & Dashboard
    HEALTH: '/api/health',
    DASHBOARD: '/api/dashboard/data'
  }
};

export default API_CONFIG;

/**
 * Helper function to build full API URLs
 */
export const buildApiUrl = (endpoint) => {
  return `${API_CONFIG.BASE_URL}${endpoint}`;
};

/**
 * Helper function for common API calls
 */
export const apiClient = {
  get: async (endpoint) => {
    const response = await fetch(buildApiUrl(endpoint));
    return response.json();
  },
  
  post: async (endpoint, data) => {
    const response = await fetch(buildApiUrl(endpoint), {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data)
    });
    return response.json();
  }
};
