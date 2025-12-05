import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../App';
import PaymentModal from '../components/PaymentModal';
import './VideoLibrary.css';

export default function VideoLibrary() {
  const { user } = useAuth();
  const [videos, setVideos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedVideo, setSelectedVideo] = useState(null);
  const [paymentSuccess, setPaymentSuccess] = useState(null);

  useEffect(() => {
    fetchVideos();
  }, []);

  const fetchVideos = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:8000/api/premium/courses');
      if (response.ok) {
        const data = await response.json();
        setVideos(data || generateSampleVideos());
      } else {
        setVideos(generateSampleVideos());
      }
    } catch (err) {
      console.error('Error fetching videos:', err);
      setVideos(generateSampleVideos());
    } finally {
      setLoading(false);
    }
  };

  const generateSampleVideos = () => [
    {
      id: 1,
      title: 'Button Mushroom Master - Intro',
      description: 'Introduction to button mushroom farming fundamentals. Learn the basics of setup, materials needed, and getting started.',
      youtubeId: 'H5mky-3W85U',
      duration: '5 min',
      thumbnail: 'https://img.youtube.com/vi/H5mky-3W85U/maxresdefault.jpg',
      isPremium: true,
      price: 500,
    },
    {
      id: 2,
      title: 'From Spawn to Bag',
      description: 'Complete walkthrough of preparing spawn and bagging for your first production cycle. Essential technique for beginners.',
      youtubeId: 'g9_Af-IfZ5g',
      duration: '10 min',
      thumbnail: 'https://img.youtube.com/vi/g9_Af-IfZ5g/maxresdefault.jpg',
      isPremium: true,
      price: 500,
    },
  ];

  const handleProceed = (phoneNumber) => {
    // Demo mode - show success message
    setPaymentSuccess({
      phone: phoneNumber,
      video: selectedVideo.title,
      amount: selectedVideo.price,
    });
    setSelectedVideo(null);

    // Auto-dismiss success message after 5 seconds
    setTimeout(() => setPaymentSuccess(null), 5000);
  };

  if (loading) {
    return <div className="video-library"><p>Loading videos...</p></div>;
  }

  return (
    <div className="video-library">
      <div className="library-header">
        <h2>🎬 Mushroom Masterclass</h2>
        <p>Learn mushroom farming techniques from expert guides</p>
      </div>

      {paymentSuccess && (
        <div className="success-banner">
          <div className="success-content">
            <span className="success-icon">✓</span>
            <div>
              <strong>Payment Request Sent!</strong>
              <p>
                M-Pesa prompt sent to {paymentSuccess.phone} for {paymentSuccess.amount} KES.
                You'll receive access to "{paymentSuccess.video}" once payment is confirmed.
              </p>
            </div>
            <button 
              className="banner-close"
              onClick={() => setPaymentSuccess(null)}
            >
              ✕
            </button>
          </div>
        </div>
      )}

      <div className="videos-grid">
        {videos.map((video) => (
          <div key={video.id} className="video-card">
            <div className="video-thumbnail">
              {video.isPremium && (
                <div className="premium-badge">🔒 PREMIUM</div>
              )}
              <iframe
                width="100%"
                height="280"
                src={`https://www.youtube.com/embed/${video.youtubeId}?controls=0&modestbranding=1&rel=0&showinfo=0&fs=0&iv_load_policy=3`}
                title={video.title}
                frameBorder="0"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
                style={{ borderRadius: '8px' }}
              ></iframe>
            </div>
            <div className="video-info">
              <h3>{video.title}</h3>
              <p className="duration">⏱️ {video.duration}</p>
              {video.isPremium && (
                <p className="price">💰 {video.price} KES</p>
              )}
              <p className="description">{video.description}</p>
              
              {video.isPremium ? (
                <button
                  className="unlock-button"
                  onClick={() => setSelectedVideo(video)}
                >
                  Unlock with M-Pesa →
                </button>
              ) : (
                <a
                  href={`https://youtu.be/${video.youtubeId}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="watch-button"
                >
                  Watch on YouTube →
                </a>
              )}
            </div>
          </div>
        ))}
      </div>

      <div className="library-footer">
        <h3>📚 Want more resources?</h3>
        <p>Check out our handbooks and expert guides for detailed information.</p>
        <Link to="/handbooks" className="footer-link">
          Browse Handbooks →
        </Link>
      </div>

      <PaymentModal
        isOpen={selectedVideo !== null}
        onClose={() => setSelectedVideo(null)}
        video={selectedVideo}
        onProceed={handleProceed}
      />
    </div>
  );
}
