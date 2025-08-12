import React, { useState } from 'react';
import './MobileFrame.css';

const MobileFrame = ({ children, device = 'iphone' }) => {
  const [isFrameVisible, setIsFrameVisible] = useState(true);

  const toggleFrame = () => {
    setIsFrameVisible(!isFrameVisible);
  };

  if (!isFrameVisible) {
    return (
      <div className="mobile-frame-container">
        <button className="frame-toggle-btn" onClick={toggleFrame}>
          📱 Show Mobile Frame
        </button>
        <div className="full-screen-view">
          {children}
        </div>
      </div>
    );
  }

  return (
    <div className="mobile-frame-container">
      <button className="frame-toggle-btn" onClick={toggleFrame}>
        🖥️ Hide Mobile Frame
      </button>
      
      <div className={`mobile-frame ${device}`}>
        {/* Phone outer frame */}
        <div className="phone-frame">
          {/* Screen bezel */}
          <div className="screen-bezel">
            {/* Status bar */}
            <div className="status-bar">
              <div className="status-left">
                <span className="time">9:41</span>
              </div>
              <div className="status-center">
                <div className="notch"></div>
              </div>
              <div className="status-right">
                <div className="signal-bars">
                  <div className="bar"></div>
                  <div className="bar"></div>
                  <div className="bar"></div>
                  <div className="bar"></div>
                </div>
                <div className="wifi-icon">📶</div>
                <div className="battery">🔋</div>
              </div>
            </div>
            
            {/* App content area */}
            <div className="app-content">
              <div className="app-viewport">
                {children}
              </div>
            </div>
            
            {/* Home indicator */}
            <div className="home-indicator"></div>
          </div>
        </div>
        
        {/* Phone buttons */}
        <div className="phone-buttons">
          <div className="volume-buttons">
            <div className="volume-up"></div>
            <div className="volume-down"></div>
          </div>
          <div className="power-button"></div>
        </div>
      </div>
      
      {/* Device selector */}
      <div className="device-selector">
        <button 
          className={device === 'iphone' ? 'active' : ''} 
          onClick={() => {}}
        >
          iPhone
        </button>
        <button 
          className={device === 'android' ? 'active' : ''} 
          onClick={() => {}}
        >
          Android
        </button>
      </div>
    </div>
  );
};

export default MobileFrame;
