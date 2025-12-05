import React, { useState, useEffect } from 'react';
import { useAuth } from '../App';

export default function ExpertMarketplace() {
  const { user } = useAuth();
  const [experts, setExperts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedSpecialty, setSelectedSpecialty] = useState('');
  const [selectedExpert, setSelectedExpert] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchExperts();
  }, []);

  const generateMockExperts = () => [
    {
      id: 1,
      name: 'Dr. Jane Wambui',
      specialty: 'General Consulting',
      phone: '+254712345678',
      email: 'jane@mushroom-experts.ke',
      location: 'Nairobi',
      bio: 'Expert in oyster and shiitake cultivation with 10+ years experience',
      consultation_fee: 500,
      rating: 4.8,
      is_verified: true,
      image: '/images/experts/Jane_wambui.webp'
    },
    {
      id: 2,
      name: 'Mr. Peter Kipchoge',
      specialty: 'Spawn Supply',
      phone: '+254723456789',
      email: 'peter@spawn-kenya.ke',
      location: 'Kiambu',
      bio: 'Supplier of quality mushroom spawn and growing kits',
      consultation_fee: 0,
      rating: 4.6,
      is_verified: true,
      image: '/images/experts/peter_kipchoge.png'
    },
    {
      id: 3,
      name: 'Ms. Grace Omondi',
      specialty: 'Market Access',
      phone: '+254734567890',
      email: 'grace@mushroom-market.ke',
      location: 'Kisumu',
      bio: 'Connects farmers with retail markets and restaurants',
      consultation_fee: 1000,
      rating: 4.7,
      is_verified: true,
      image: '/images/experts/grace_omondi.png'
    }
  ];

  const fetchExperts = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:8000/api/experts/');
      if (response.ok) {
        const data = await response.json();
        const expertsData = Array.isArray(data) && data.length > 0 ? data : generateMockExperts();
        console.log('✓ Fetched experts from API:', expertsData);
        setExperts(expertsData);
        setError(null);
      } else {
        console.log('API returned non-ok status, using mock data');
        setExperts(generateMockExperts());
      }
    } catch (err) {
      console.error('Error fetching experts:', err);
      console.log('Using mock data as fallback');
      setExperts(generateMockExperts());
      setError('Using demo data');
    } finally {
      setLoading(false);
    }
  };

  const filtered = selectedSpecialty && experts.length > 0
    ? experts.filter(e => e.specialty === selectedSpecialty)
    : experts;

  useEffect(() => {
    console.log('Selected Specialty:', selectedSpecialty);
    console.log('Total Experts:', experts.length, experts);
    console.log('Filtered Results:', filtered.length, filtered);
  }, [selectedSpecialty, experts, filtered]);

  if (loading) {
    return <div className="expert-marketplace"><p>Loading experts...</p></div>;
  }

  return (
    <div className="expert-marketplace">
      <h2>👨‍🌾 Expert Marketplace</h2>
      <p style={{ marginBottom: '2rem', color: '#666' }}>
        Connect with verified mushroom farming experts ({filtered.length} found)
      </p>

      <div className="card" style={{ marginBottom: '2rem' }}>
        <h3>Filter by Specialty</h3>
        <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap', marginTop: '1rem', alignItems: 'center' }}>
          <button
            className={`btn ${selectedSpecialty === '' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedSpecialty('')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            All Experts
          </button>
          <button
            className={`btn ${selectedSpecialty === 'Spawn Supply' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedSpecialty('Spawn Supply')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            Buy Spawn
          </button>
          <button
            className={`btn ${selectedSpecialty === 'Market Access' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedSpecialty('Market Access')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            Sell Mushrooms
          </button>
          <button
            className={`btn ${selectedSpecialty === 'General Consulting' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedSpecialty('General Consulting')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            Consult Expert
          </button>
        </div>
      </div>

      {filtered.length === 0 ? (
        <div className="card" style={{ padding: '2rem', textAlign: 'center', color: '#666' }}>
          <p>No experts found for this specialty. Please try another filter.</p>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '2rem' }}>
          {filtered.map(expert => (
            <div key={expert.id} className="card" style={{ overflow: 'hidden', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
            {/* Expert Profile Image */}
            <div style={{
              width: '100%',
              height: '250px',
              backgroundColor: '#f0f0f0',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '3rem',
              marginBottom: '1rem',
              overflow: 'hidden'
            }}>
              {expert.image ? (
                <img 
                  src={expert.image} 
                  alt={expert.name}
                  style={{ 
                    width: '100%', 
                    height: '100%', 
                    objectFit: 'contain',
                    objectPosition: 'center'
                  }}
                  onError={(e) => {
                    e.target.style.display = 'none';
                    e.target.nextSibling.style.display = 'flex';
                  }}
                />
              ) : (
                <span>👨‍🔬</span>
              )}
              <span style={{ 
                display: 'none',
                width: '100%',
                height: '100%',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '3rem'
              }}>
                👨‍🔬
              </span>
            </div>

            <div style={{ padding: '0 1rem 1rem 1rem', display: 'flex', flexDirection: 'column', flex: 1 }}>
              <div style={{ marginBottom: '1rem' }}>
                <h3 style={{ color: '#0E4C36', margin: '0 0 0.5rem 0' }}>{expert.name}</h3>
                <p style={{ color: '#888', fontSize: '0.9rem', margin: 0 }}>
                  {expert.specialty} • {expert.location}
                </p>
                {expert.is_verified && <span style={{ color: '#5EBB5E', fontWeight: 'bold', display: 'inline-block', marginTop: '0.5rem' }}>✓ Verified</span>}
              </div>

              <p style={{ marginBottom: '1rem', flex: 1 }}>{expert.bio}</p>

              <div style={{ marginBottom: '1rem' }}>
                <p style={{ margin: '0 0 0.5rem 0' }}><strong>Rating:</strong> ⭐ {expert.rating}/5</p>
                {expert.consultation_fee > 0 && <p style={{ margin: 0 }}><strong>Consultation Fee:</strong> Ksh {expert.consultation_fee}</p>}
              </div>

              <div style={{ marginBottom: '1rem' }}>
                <p style={{ margin: '0 0 0.5rem 0' }}><strong>Contact:</strong></p>
                <p style={{ margin: '0 0 0.25rem 0' }}>📱 {expert.phone}</p>
                <p style={{ margin: 0 }}>📧 {expert.email}</p>
              </div>

              <button className="btn btn-primary" style={{ width: '100%', marginTop: 'auto' }}>
                Request Callback
              </button>
            </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
