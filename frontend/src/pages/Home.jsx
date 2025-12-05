import React from 'react';
import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div className="home">
      {/* Hero Banner Section */}
      <section className="hero-banner" style={{
        background: 'linear-gradient(135deg, #0E4C36 0%, #1a6b4f 100%)',
        color: 'white',
        padding: '4rem 2rem',
        borderRadius: '8px',
        marginBottom: '2rem',
        textAlign: 'center',
        boxShadow: '0 4px 6px rgba(14, 76, 54, 0.1)'
      }}>
        <h1 style={{ fontSize: '2.5rem', fontWeight: 'bold', marginBottom: '1rem' }}>
          Transform Your Mushroom Farm with Smart Technology
        </h1>
        <p style={{ fontSize: '1.2rem', marginBottom: '1.5rem', opacity: 0.95, maxWidth: '600px', margin: '0 auto 1.5rem' }}>
          Monitor crop health in real-time, connect with experts, and access proven farming guides—all in one platform.
        </p>
        <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center', flexWrap: 'wrap' }}>
          <Link to="/crop-health" className="btn btn-primary" style={{
            backgroundColor: '#5EBB5E',
            color: '#0E4C36',
            padding: '0.75rem 1.5rem',
            borderRadius: '4px',
            textDecoration: 'none',
            fontWeight: 'bold',
            fontSize: '1rem',
            transition: 'all 0.3s ease'
          }}>
            Start Monitoring Now
          </Link>
          <button style={{
            backgroundColor: 'transparent',
            color: 'white',
            border: '2px solid white',
            padding: '0.75rem 1.5rem',
            borderRadius: '4px',
            fontWeight: 'bold',
            fontSize: '1rem',
            cursor: 'pointer',
            transition: 'all 0.3s ease'
          }}>
            Learn More
          </button>
        </div>
      </section>

      {/* Video Section */}
      <section className="hero" style={{ marginBottom: '2rem', borderRadius: '8px', overflow: 'hidden' }}>
        <div style={{ position: 'relative', width: '100%', paddingBottom: '56.25%', height: 0 }}>
          <iframe
            style={{
              position: 'absolute',
              top: 0,
              left: 0,
              width: '100%',
              height: '100%',
              border: 'none',
              borderRadius: '8px'
            }}
            src="https://www.youtube.com/embed/EeenOn18KMg?controls=0&modestbranding=1&rel=0&showinfo=0&fs=0&iv_load_policy=3"
            title="Uyoga Mushroom Farming"
            allowFullScreen
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
          />
        </div>
      </section>

      <section className="feature-cards">
        <div className="feature-card">
          <h3>🌡️ Check Crop Health</h3>
          <p>Monitor temperature, humidity, and spot problems early. Get instant health assessments based on your crop conditions.</p>
          <Link to="/crop-health" className="btn btn-primary" style={{ display: 'inline-block', marginTop: '1rem' }}>
            Check Now
          </Link>
        </div>

        <div className="feature-card">
          <h3>👨‍🌾 Expert Marketplace</h3>
          <p>Connect with verified mushroom farming experts. Get advice, buy supplies, and access market opportunities.</p>
          <Link to="/experts" className="btn btn-primary" style={{ display: 'inline-block', marginTop: '1rem' }}>
            Browse Experts
          </Link>
        </div>

        <div className="feature-card">
          <h3>📚 Grower's Handbook</h3>
          <p>Download comprehensive guides for all experience levels. Learn best practices from spawn to harvest.</p>
          <Link to="/handbooks" className="btn btn-primary" style={{ display: 'inline-block', marginTop: '1rem' }}>
            View Guides
          </Link>
        </div>
      </section>

      <section className="cta-banner" style={{ backgroundColor: '#5EBB5E', color: 'white', padding: '2rem', borderRadius: '8px', textAlign: 'center', marginTop: '2rem' }}>
        <h3>Ready to upgrade your yields?</h3>
        <p style={{ marginTop: '0.5rem' }}>Get personalized advice from certified experts</p>
        <button className="btn btn-primary" style={{ marginTop: '1rem', backgroundColor: 'white', color: '#0E4C36' }}>
          Request Expert Callback
        </button>
      </section>
    </div>
  );
}
