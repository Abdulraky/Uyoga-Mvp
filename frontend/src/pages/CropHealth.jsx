import React, { useState } from 'react';

export default function CropHealth() {
  const [formData, setFormData] = useState({
    farmerName: '',
    location: '',
    cropStage: 'spawn_running',
    temperature: '',
    humidity: '',
    substrate: 'sawdust',
    hasMold: false,
    notes: ''
  });

  const [assessment, setAssessment] = useState(null);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    const temp = parseFloat(formData.temperature);
    const humidity = parseFloat(formData.humidity);
    const hasMold = formData.hasMold;

    let status = 'healthy';
    let recommendations = [];

    if (temp >= 22 && temp <= 28) {
      recommendations.push('✓ Temperature is optimal (22-28°C)');
    } else if (temp < 22) {
      recommendations.push('⚠ Temperature too low. Increase heating. Ideal: 22-28°C');
      status = 'stressed';
    } else {
      recommendations.push('⚠ Temperature too high. Improve ventilation. Ideal: 22-28°C');
      status = 'stressed';
    }

    if (humidity >= 70 && humidity <= 90) {
      recommendations.push('✓ Humidity is optimal (70-90%)');
    } else if (humidity < 70) {
      recommendations.push('⚠ Humidity too low. Mist frequently. Ideal: 70-90%');
      status = 'stressed';
    } else {
      recommendations.push('⚠ Humidity too high. Improve ventilation. Ideal: 70-90%');
      status = 'stressed';
    }

    if (hasMold) {
      recommendations.push('🚨 Mold detected! Increase air circulation and reduce humidity immediately');
      status = 'critical';
    }

    setAssessment({
      status,
      recommendations,
      message: status === 'healthy' 
        ? 'Your crop conditions look healthy.' 
        : 'Your crop might be under stress. Check substrate and humidity levels.'
    });
  };

  return (
    <div className="crop-health">
      <h2>🌡️ Crop Health Check</h2>
      <p style={{ marginBottom: '2rem', color: '#666' }}>
        Enter your crop details to get an instant health assessment
      </p>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2rem' }}>
        <div className="card">
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label>Farmer Name</label>
              <input
                type="text"
                name="farmerName"
                value={formData.farmerName}
                onChange={handleChange}
                placeholder="Your name"
              />
            </div>

            <div className="form-group">
              <label>Location (County/Sub-county)</label>
              <input
                type="text"
                name="location"
                value={formData.location}
                onChange={handleChange}
                placeholder="e.g., Nairobi, Makadara"
              />
            </div>

            <div className="form-group">
              <label>Crop Stage</label>
              <select name="cropStage" value={formData.cropStage} onChange={handleChange}>
                <option value="spawn_running">Spawn Running</option>
                <option value="pinning">Pinning</option>
                <option value="fruiting">Fruiting</option>
              </select>
            </div>

            <div className="form-group">
              <label>Temperature (°C)</label>
              <input
                type="number"
                name="temperature"
                value={formData.temperature}
                onChange={handleChange}
                placeholder="e.g., 25"
                step="0.1"
              />
            </div>

            <div className="form-group">
              <label>Humidity (%)</label>
              <input
                type="number"
                name="humidity"
                value={formData.humidity}
                onChange={handleChange}
                placeholder="e.g., 80"
                step="0.1"
              />
            </div>

            <div className="form-group">
              <label>Substrate Used</label>
              <select name="substrate" value={formData.substrate} onChange={handleChange}>
                <option value="sawdust">Sawdust</option>
                <option value="straw">Straw</option>
                <option value="compost">Compost</option>
                <option value="mixed">Mixed</option>
              </select>
            </div>

            <div className="form-group">
              <label>
                <input
                  type="checkbox"
                  name="hasMold"
                  checked={formData.hasMold}
                  onChange={handleChange}
                />
                {' '}Visible mold or discoloration?
              </label>
            </div>

            <div className="form-group">
              <label>Notes</label>
              <textarea
                name="notes"
                value={formData.notes}
                onChange={handleChange}
                placeholder="Any additional observations..."
                rows="3"
              />
            </div>

            <button type="submit" className="btn btn-primary" style={{ width: '100%' }}>
              Check Crop Health
            </button>
          </form>
        </div>

        <div>
          {assessment && (
            <div className={`card alert alert-${assessment.status === 'healthy' ? 'success' : assessment.status === 'critical' ? 'error' : 'warning'}`}>
              <h3 style={{ marginBottom: '1rem' }}>Assessment Result</h3>
              <p style={{ fontSize: '1.1rem', fontWeight: 'bold', marginBottom: '1rem' }}>
                {assessment.message}
              </p>
              <h4 style={{ marginBottom: '1rem' }}>Recommendations:</h4>
              <ul style={{ marginLeft: '1.5rem' }}>
                {assessment.recommendations.map((rec, idx) => (
                  <li key={idx} style={{ marginBottom: '0.5rem' }}>{rec}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
