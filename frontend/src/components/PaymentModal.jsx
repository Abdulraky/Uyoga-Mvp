import React, { useState } from 'react';
import './PaymentModal.css';

export default function PaymentModal({ isOpen, onClose, video, onProceed }) {
  const [phoneNumber, setPhoneNumber] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handlePhoneChange = (e) => {
    const value = e.target.value;
    setPhoneNumber(value);
    setError('');
  };

  const validatePhoneNumber = (phone) => {
    // Accept Kenyan format: 254XXX or +254XXX or 07XX
    const kenyanPhoneRegex = /^(254|\+254|0)?([71][0-9]{8})$/;
    return kenyanPhoneRegex.test(phone.replace(/\s/g, ''));
  };

  const normalizePhoneNumber = (phone) => {
    let normalized = phone.replace(/\s/g, '');
    if (normalized.startsWith('0')) {
      normalized = '254' + normalized.slice(1);
    } else if (normalized.startsWith('+')) {
      normalized = normalized.slice(1);
    }
    return normalized;
  };

  const handleProceed = async () => {
    if (!phoneNumber.trim()) {
      setError('Please enter your phone number');
      return;
    }

    if (!validatePhoneNumber(phoneNumber)) {
      setError('Please enter a valid Kenyan phone number (e.g., 254711234567 or 0711234567)');
      return;
    }

    setLoading(true);
    const normalizedPhone = normalizePhoneNumber(phoneNumber);
    
    // Simulate API call
    setTimeout(() => {
      onProceed(normalizedPhone);
      setLoading(false);
      setPhoneNumber('');
    }, 1000);
  };

  if (!isOpen) return null;

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <button className="modal-close" onClick={onClose}>✕</button>
        
        <div className="modal-header">
          <h2>🔒 Unlock Premium Video</h2>
          <p>Get access to exclusive farming techniques</p>
        </div>

        <div className="video-preview">
          <h3>{video?.title}</h3>
          <p className="preview-desc">{video?.description}</p>
          <div className="price-tag">500 KES</div>
        </div>

        <div className="payment-form">
          <label>M-Pesa Phone Number</label>
          <div className="phone-input-group">
            <span className="prefix">🇰🇪</span>
            <input
              type="tel"
              placeholder="254711234567 or 0711234567"
              value={phoneNumber}
              onChange={handlePhoneChange}
              disabled={loading}
              className={error ? 'input-error' : ''}
            />
          </div>
          {error && <p className="error-message">{error}</p>}
          
          <div className="info-box">
            <p>💡 <strong>Demo Mode:</strong> Enter any valid Kenyan phone number to see the payment flow</p>
          </div>

          <div className="payment-details">
            <div className="detail-row">
              <span>Video Title:</span>
              <span className="detail-value">{video?.title}</span>
            </div>
            <div className="detail-row">
              <span>Amount:</span>
              <span className="detail-value">500 KES</span>
            </div>
            <div className="detail-row">
              <span>Payment Method:</span>
              <span className="detail-value">M-Pesa</span>
            </div>
          </div>

          <button 
            className="proceed-button"
            onClick={handleProceed}
            disabled={loading}
          >
            {loading ? 'Processing...' : 'Proceed to M-Pesa Payment'}
          </button>

          <p className="disclaimer">
            You will receive an M-Pesa prompt on your phone to complete the payment.
          </p>
        </div>
      </div>
    </div>
  );
}
