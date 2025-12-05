import React, { useState, useEffect } from 'react';
import { useAuth } from '../App';

export default function GrowerHandbook() {
  const { user } = useAuth();
  const [handbooks, setHandbooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedCategory, setSelectedCategory] = useState('');
  const [purchased, setPurchased] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchHandbooks();
    fetchPurchases();
  }, [user]);

  const generateMockHandbooks = () => [
    {
      id: 1,
      title: "Beginner's Guide to Oyster Mushroom Farming",
      description: 'Complete step-by-step guide for beginners starting their first mushroom crop',
      author: 'Dr. Jane Wambui',
      category: 'beginner',
      price: 299,
      pages: 45
    },
    {
      id: 2,
      title: 'Shiitake Cultivation Masterclass',
      description: 'Advanced techniques for maximizing shiitake yields and quality',
      author: 'Prof. David Kipchoge',
      category: 'advanced',
      price: 699,
      pages: 120
    },
    {
      id: 3,
      title: 'Pest & Disease Management in Mushroom Farms',
      description: 'Comprehensive guide to identifying and treating common mushroom diseases',
      author: 'Dr. Grace Omondi',
      category: 'intermediate',
      price: 499,
      pages: 78
    },
    {
      id: 4,
      title: 'Sustainable Substrate Production',
      description: 'Learn eco-friendly methods to prepare high-quality growing substrates',
      author: 'Mr. Samuel Kipyego',
      category: 'intermediate',
      price: 399,
      pages: 56
    }
  ];

  const fetchHandbooks = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:8000/api/handbooks/');
      if (response.ok) {
        const data = await response.json();
        const handbooksData = Array.isArray(data) && data.length > 0 ? data : generateMockHandbooks();
        console.log('✓ Fetched handbooks from API:', handbooksData);
        setHandbooks(handbooksData);
        setError(null);
      } else {
        console.log('API returned non-ok status, using mock data');
        setHandbooks(generateMockHandbooks());
      }
    } catch (err) {
      console.error('Error fetching handbooks:', err);
      console.log('Using mock data as fallback');
      setHandbooks(generateMockHandbooks());
    } finally {
      setLoading(false);
    }
  };

  const fetchPurchases = async () => {
    try {
      const userId = user?.id || 1;
      const response = await fetch(`http://localhost:8000/api/handbooks/user/${userId}/handbooks`);
      if (response.ok) {
        const data = await response.json();
        setPurchased(data.map(h => h.id) || []);
      }
    } catch (err) {
      console.error('Error fetching purchases:', err);
    }
  };

  const handlePurchase = async (handbookId) => {
    try {
      const userId = user?.id || 1;
      const response = await fetch(`http://localhost:8000/api/handbooks/${handbookId}/purchase`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: userId })
      });
      
      if (response.ok) {
        setPurchased([...purchased, handbookId]);
        alert('✓ Purchase successful! Your handbook is ready to access.');
      } else {
        alert('Purchase failed. Please try again.');
      }
    } catch (err) {
      console.error('Purchase error:', err);
      alert('Purchase failed. Please try again.');
    }
  };

  const filtered = selectedCategory && handbooks.length > 0
    ? handbooks.filter(h => h.category === selectedCategory)
    : handbooks;

  useEffect(() => {
    console.log('Selected Category:', selectedCategory);
    console.log('Total Handbooks:', handbooks.length, handbooks);
    console.log('Filtered Results:', filtered.length, filtered);
  }, [selectedCategory, handbooks, filtered]);

  if (loading) {
    return <div className="grower-handbook"><p>Loading handbooks...</p></div>;
  }

  return (
    <div className="grower-handbook">
      <h2>📚 Grower's Handbook</h2>
      <p style={{ marginBottom: '2rem', color: '#666' }}>
        Access comprehensive growing guides to improve your farming ({filtered.length} found)
      </p>

      <div className="card" style={{ marginBottom: '2rem' }}>
        <h3>Filter by Level</h3>
        <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap', marginTop: '1rem', alignItems: 'center' }}>
          <button
            className={`btn ${selectedCategory === '' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedCategory('')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            All Guides
          </button>
          <button
            className={`btn ${selectedCategory === 'beginner' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedCategory('beginner')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            Beginner
          </button>
          <button
            className={`btn ${selectedCategory === 'intermediate' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedCategory('intermediate')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            Intermediate
          </button>
          <button
            className={`btn ${selectedCategory === 'advanced' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setSelectedCategory('advanced')}
            style={{ height: '44px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
          >
            Advanced
          </button>
        </div>
      </div>

      {filtered.length === 0 ? (
        <div className="card" style={{ padding: '2rem', textAlign: 'center', color: '#666' }}>
          <p>No handbooks found in this level. Please try another filter.</p>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '2rem' }}>
          {filtered.map(handbook => (
          <div key={handbook.id} className="card" style={{ display: 'flex', flexDirection: 'column' }}>
            <div style={{ marginBottom: '1rem' }}>
              <h3 style={{ color: '#0E4C36' }}>{handbook.title}</h3>
              <p style={{ color: '#888', fontSize: '0.85rem' }}>
                by {handbook.author}
              </p>
            </div>

            <p style={{ marginBottom: '1rem', color: '#666', flex: 1 }}>{handbook.description}</p>

            <div style={{ marginBottom: '1rem', paddingBottom: '1rem', borderBottom: '1px solid #eee' }}>
              <p style={{ margin: '0 0 0.5rem 0' }}><strong>Pages:</strong> {handbook.pages}</p>
              <p style={{ margin: 0 }}><strong>Level:</strong> <span style={{ 
                textTransform: 'capitalize',
                color: handbook.category === 'beginner' ? '#5EBB5E' : handbook.category === 'intermediate' ? '#8B6F47' : '#0E4C36',
                fontWeight: 'bold'
              }}>{handbook.category}</span></p>
            </div>

            <div style={{ paddingBottom: '1rem' }}>
              <p style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#0E4C36', margin: 0 }}>
                Ksh {handbook.price}
              </p>
            </div>

            {purchased.includes(handbook.id) ? (
              <button className="btn btn-secondary" style={{ width: '100%', marginTop: 'auto' }}>
                ✓ Download PDF
              </button>
            ) : (
              <button 
                className="btn btn-primary" 
                style={{ width: '100%', marginTop: 'auto' }}
                onClick={() => handlePurchase(handbook.id)}
              >
                Download for Ksh {handbook.price}
              </button>
            )}
          </div>
          ))}
        </div>
      )}
    </div>
  );
}
