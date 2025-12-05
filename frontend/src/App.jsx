import React, { useState, useEffect, createContext, useContext } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useNavigate } from 'react-router-dom';
import './App.css';
import Home from './pages/Home';
import DashboardEnhanced from './pages/DashboardEnhanced';
import ProductionCycles from './pages/ProductionCycles';
import CropHealth from './pages/CropHealth';
import ExpertMarketplace from './pages/ExpertMarketplace';
import GrowerHandbook from './pages/GrowerHandbook';
import VideoLibrary from './pages/VideoLibrary';
import Login from './pages/Login';

// Auth Context
const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is stored in localStorage
    const storedUser = localStorage.getItem('user');
    if (storedUser) {
      try {
        setUser(JSON.parse(storedUser));
      } catch (e) {
        console.error('Error parsing stored user:', e);
      }
    }
    setLoading(false);
  }, []);

  const login = (userData) => {
    setUser(userData);
    localStorage.setItem('user', JSON.stringify(userData));
  };

  const logout = () => {
    setUser(null);
    localStorage.removeItem('user');
    localStorage.removeItem('authToken');
  };

  return (
    <AuthContext.Provider value={{ user, setUser, login, logout, loading }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};

function AppContent() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  return (
    <div className="app">
      <nav className="navbar" style={{ backgroundColor: '#0E4C36' }}>
        <div className="container">
          <div className="nav-brand">
            <h1><span>🍄</span> Uyoga</h1>
            <p className="tagline">Smart Mushroom Farming</p>
          </div>
          <ul className="nav-links">
            <li><Link to="/">Home</Link></li>
            {user ? (
              <>
                <li><Link to="/dashboard">Dashboard</Link></li>
                <li><Link to="/production-cycles">My Cycles</Link></li>
                <li><Link to="/crop-health">Crop Health</Link></li>
                <li><Link to="/videos">Masterclass</Link></li>
                <li><Link to="/experts">Experts</Link></li>
                <li><Link to="/handbooks">Handbooks</Link></li>
                <li style={{ marginLeft: 'auto', display: 'flex', alignItems: 'center', gap: '10px' }}>
                  <span style={{ fontSize: '14px' }}>{user.name || user.phone}</span>
                  <button
                    onClick={() => {
                      logout();
                      navigate('/');
                    }}
                    style={{
                      padding: '8px 16px',
                      background: '#F3EFEA',
                      border: 'none',
                      borderRadius: '6px',
                      cursor: 'pointer',
                      fontSize: '14px',
                      fontWeight: '600',
                      color: '#0E4C36',
                      transition: 'all 0.3s ease'
                    }}
                    onMouseEnter={(e) => e.target.style.background = '#e8e3dc'}
                    onMouseLeave={(e) => e.target.style.background = '#F3EFEA'}
                  >
                    Logout
                  </button>
                </li>
              </>
            ) : (
              <li style={{ marginLeft: 'auto' }}>
                <Link to="/login" style={{ background: '#F3EFEA', padding: '8px 16px', borderRadius: '6px', color: '#0E4C36', fontWeight: '600' }}>
                  Login
                </Link>
              </li>
            )}
          </ul>
        </div>
      </nav>

      <main className="main-content">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/login" element={<Login />} />
          {user ? (
            <>
              <Route path="/dashboard" element={<DashboardEnhanced />} />
              <Route path="/production-cycles" element={<ProductionCycles />} />
              <Route path="/crop-health" element={<CropHealth />} />
              <Route path="/videos" element={<VideoLibrary />} />
              <Route path="/experts" element={<ExpertMarketplace />} />
              <Route path="/handbooks" element={<GrowerHandbook />} />
            </>
          ) : (
            <Route path="*" element={<Home />} />
          )}
        </Routes>
      </main>

      <footer className="footer" style={{ backgroundColor: '#0E4C36' }}>
        <p>&copy; 2025 Uyoga - Empowering Mushroom Farmers</p>
      </footer>
    </div>
  );
}

function App() {
  return (
    <AuthProvider>
      <Router>
        <AppContent />
      </Router>
    </AuthProvider>
  );
}

export default App;
