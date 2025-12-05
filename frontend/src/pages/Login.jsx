import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import './Login.css';
import { useAuth } from '../App';

export default function Login() {
  const navigate = useNavigate();
  const { user, login } = useAuth();
  const [activeTab, setActiveTab] = useState('phone'); // 'phone' or 'google'
  const [phone, setPhone] = useState('');
  const [otp, setOtp] = useState('');
  const [generatedOtp, setGeneratedOtp] = useState(null);
  const [showOtpInput, setShowOtpInput] = useState(false);
  const [showRoleSelection, setShowRoleSelection] = useState(false);
  const [selectedRole, setSelectedRole] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  // Format phone number to Kenya format
  const formatPhoneNumber = (value) => {
    // Remove all non-digits
    const digits = value.replace(/\D/g, '');
    
    // If starts with 0, convert to 254
    if (digits.startsWith('0')) {
      return '254' + digits.slice(1);
    }
    
    // If already 254, keep it
    if (digits.startsWith('254')) {
      return digits;
    }
    
    // Otherwise add 254
    return '254' + digits;
  };

  // Validate phone format
  const isValidPhone = (phoneNumber) => {
    const formattedPhone = formatPhoneNumber(phoneNumber);
    // Kenya phone: 254 + 9 digits
    return /^254\d{9}$/.test(formattedPhone);
  };

  // Handle phone OTP request
  const handleSendOtp = async (e) => {
    e.preventDefault();
    setError('');
    
    if (!isValidPhone(phone)) {
      setError('Invalid phone number. Use format: 07XXXXXXXXX or +254XXXXXXXXX');
      return;
    }

    setLoading(true);
    
    try {
      // Call backend API
      const response = await fetch('http://localhost:8000/api/otp/send', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ phone })
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to send OTP');
      }
      
      const data = await response.json();
      
      // Store OTP for verification (demo mode)
      setGeneratedOtp(data.demo_otp);
      setShowOtpInput(true);
      
      console.log('✓ OTP sent to:', data.phone);
      console.log('📱 Demo OTP:', data.demo_otp);
    } catch (err) {
      setError(err.message || 'Failed to send OTP. Is the backend running?');
      console.error('OTP send error:', err);
    } finally {
      setLoading(false);
    }
  };

  // Handle OTP verification
  const handleVerifyOtp = async (e) => {
    e.preventDefault();
    setError('');
    
    if (otp !== generatedOtp) {
      setError('Invalid OTP. Please try again.');
      return;
    }

    setLoading(true);
    
    try {
      // Call backend API to verify OTP
      const response = await fetch('http://localhost:8000/api/otp/verify', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          phone: formatPhoneNumber(phone),
          otp_code: otp 
        })
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to verify OTP');
      }
      
      const data = await response.json();
      
      // Store user data temporarily and show role selection
      localStorage.setItem('tempUserData', JSON.stringify({
        id: data.user.id,
        phone: data.user.phone,
        name: data.user.name,
        email: data.user.email,
        loginMethod: 'phone-otp',
        isNewUser: data.is_new_user
      }));
      localStorage.setItem('authToken', data.token);
      
      console.log('✓ Phone OTP verified, showing role selection');
      setShowRoleSelection(true);
      setShowOtpInput(false);
    } catch (err) {
      setError(err.message || 'Failed to verify OTP');
      console.error('OTP verify error:', err);
    } finally {
      setLoading(false);
    }
  };

  // Handle Google OAuth
  const handleGoogleLogin = () => {
    setError('');
    setLoading(true);
    
    try {
      // Demo: simulate Google OAuth
      const userData = {
        id: Math.floor(Math.random() * 10000),
        name: 'Google User',
        email: 'user@gmail.com',
        photo: 'https://lh3.googleusercontent.com/a/default-user=s96-c',
        loginMethod: 'google-oauth'
      };
      
      // Store user data and show role selection
      localStorage.setItem('tempUserData', JSON.stringify(userData));
      localStorage.setItem('authToken', 'google-' + Date.now());
      
      console.log('✓ Google login successful, showing role selection');
      setShowRoleSelection(true);
    } catch (err) {
      setError('Google login failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // Handle role selection
  const handleRoleSelection = (role) => {
    setSelectedRole(role);
    setLoading(true);
    
    try {
      const tempUserData = JSON.parse(localStorage.getItem('tempUserData'));
      const userData = {
        ...tempUserData,
        role: role
      };
      
      login(userData);
      console.log(`✓ Logged in as ${role}`);
      
      // Redirect based on role
      const redirectPath = role === 'expert' ? '/experts' : '/dashboard';
      navigate(redirectPath);
    } catch (err) {
      setError('Failed to complete login. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <div className="login-header">
          <h1>🍄 Uyoga</h1>
          <p>Smart Mushroom Farming</p>
          <h2>{showRoleSelection ? 'Select Your Role' : 'Welcome Back'}</h2>
        </div>

        {error && <div className="error-banner">{error}</div>}

        {/* Role Selection Screen */}
        {showRoleSelection && (
          <div className="role-selection-container">
            <p className="role-subtitle">How would you like to use Uyoga?</p>
            
            <div className="role-grid">
              <button
                className={`role-card ${selectedRole === 'farmer' ? 'selected' : ''}`}
                onClick={() => handleRoleSelection('farmer')}
                disabled={loading}
              >
                <div className="role-icon">🚜</div>
                <div className="role-title">Farmer</div>
                <div className="role-description">Grow mushrooms, track health, get expert advice</div>
              </button>

              <button
                className={`role-card ${selectedRole === 'expert' ? 'selected' : ''}`}
                onClick={() => handleRoleSelection('expert')}
                disabled={loading}
              >
                <div className="role-icon">👨‍🌾</div>
                <div className="role-title">Expert</div>
                <div className="role-description">Share expertise, provide consultations, sell guides</div>
              </button>
            </div>

            <button
              type="button"
              className="btn btn-secondary"
              onClick={() => {
                setShowRoleSelection(false);
                setSelectedRole(null);
                setShowOtpInput(false);
                setOtp('');
                setGeneratedOtp(null);
              }}
              disabled={loading}
            >
              ← Change Login Method
            </button>
          </div>
        )}

        {/* Login Tabs - Only show if not selecting role */}
        {!showRoleSelection && (
          <>
            <div className="login-tabs">
              <button 
                className={`tab-button ${activeTab === 'phone' ? 'active' : ''}`}
                onClick={() => {
                  setActiveTab('phone');
                  setError('');
                  setShowOtpInput(false);
                  setOtp('');
                }}
              >
                📱 Phone + OTP
              </button>
              <button 
                className={`tab-button ${activeTab === 'google' ? 'active' : ''}`}
                onClick={() => {
                  setActiveTab('google');
                  setError('');
                }}
              >
                🔐 Google
              </button>
            </div>

            {/* Phone + OTP Tab */}
            {activeTab === 'phone' && (
              <form onSubmit={showOtpInput ? handleVerifyOtp : handleSendOtp} className="login-form">
                {!showOtpInput ? (
                  <>
                    <div className="form-group">
                      <label>Phone Number</label>
                      <input
                        type="tel"
                        placeholder="07XXXXXXXXX or +254XXXXXXXXX"
                        value={phone}
                        onChange={(e) => setPhone(e.target.value)}
                        disabled={loading}
                        required
                      />
                      <small>We'll send you a 6-digit code</small>
                    </div>

                    <button 
                      type="submit" 
                      className="btn btn-primary"
                      disabled={loading}
                    >
                      {loading ? '⏳ Sending...' : '📤 Send OTP'}
                    </button>
                  </>
                ) : (
                  <>
                    <div className="form-group">
                      <label>Enter OTP</label>
                      <div className="otp-demo-notice">
                        ℹ️ Demo Mode: OTP = <strong>{generatedOtp}</strong>
                      </div>
                      <input
                        type="text"
                        placeholder="000000"
                        value={otp}
                        onChange={(e) => setOtp(e.target.value.slice(0, 6))}
                        maxLength="6"
                        disabled={loading}
                        required
                      />
                      <small>Check console if OTP not visible above</small>
                    </div>

                    <button 
                      type="submit" 
                      className="btn btn-primary"
                      disabled={loading}
                    >
                      {loading ? '⏳ Verifying...' : '✓ Verify OTP'}
                    </button>

                    <button
                      type="button"
                      className="btn btn-secondary"
                      onClick={() => {
                        setShowOtpInput(false);
                        setOtp('');
                        setGeneratedOtp(null);
                      }}
                      disabled={loading}
                    >
                      ← Back
                    </button>
                  </>
                )}
              </form>
            )}

            {/* Google OAuth Tab */}
            {activeTab === 'google' && (
              <div className="google-login-section">
                <button
                  onClick={handleGoogleLogin}
                  className="btn btn-google"
                  disabled={loading}
                >
                  {loading ? '⏳ Signing in...' : '🔐 Sign in with Google'}
                </button>
                <p className="google-note">
                  Sign in securely with your Google account. Your profile information will be auto-filled.
                </p>
              </div>
            )}

            {/* Demo Mode Notice */}
            <div className="demo-notice">
              💡 <strong>Demo Mode:</strong> OTP shown on screen. In production, SMS will be sent.
            </div>
          </>
        )}
      </div>
    </div>
  );
}
