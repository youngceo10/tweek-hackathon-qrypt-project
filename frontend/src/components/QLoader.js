import React from 'react';
import { motion } from 'framer-motion';

// Stylized animated Q loader for QRYPT
const QLoader = ({ size = 64, color = '#6a6cff', duration = 1.6, text = 'Processing' }) => {
  const ring = {
    hidden: { pathLength: 0, opacity: 0.2 },
    visible: {
      pathLength: [0, 1, 0],
      opacity: [0.2, 1, 0.2],
      transition: { duration, ease: 'easeInOut', repeat: Infinity }
    }
  };

  const tail = {
    hidden: { pathLength: 0, opacity: 0 },
    visible: {
      pathLength: [0, 1, 0],
      opacity: [0, 1, 0],
      transition: { duration, ease: 'easeInOut', repeat: Infinity, delay: duration * 0.15 }
    }
  };

  return (
    <div style={{ display: 'inline-flex', flexDirection: 'column', alignItems: 'center', gap: 8 }}>
      <motion.svg
        width={size}
        height={size}
        viewBox="0 0 100 100"
        initial="hidden"
        animate="visible"
      >
        {/* Q ring */}
        <motion.circle
          cx="50"
          cy="50"
          r="28"
          fill="none"
          stroke={color}
          strokeWidth="8"
          strokeLinecap="round"
          variants={ring}
        />
        {/* Q tail */}
        <motion.path
          d="M66 66 L80 80"
          stroke={color}
          strokeWidth="8"
          strokeLinecap="round"
          variants={tail}
        />
      </motion.svg>
      {text && (
        <div style={{ fontSize: 12, color: '#6b7280' }}>{text}</div>
      )}
    </div>
  );
};

export default QLoader;
