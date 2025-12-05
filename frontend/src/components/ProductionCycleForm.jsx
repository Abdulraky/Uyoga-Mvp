import React, { useState } from 'react';
import { createProductionCycle } from '../services/api';

export default function ProductionCycleForm({ userId, onCycleCreated, onClose }) {
  const [formData, setFormData] = useState({
    crop_id: userId,
    cycle_number: 1,
    mushroom_type: 'Button',
    expected_yield: 50,
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'expected_yield' ? parseFloat(value) : value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      const payload = {
        crop_id: formData.crop_id,
        cycle_number: formData.cycle_number,
        expected_yield: formData.expected_yield,
      };
      console.log('Submitting payload:', payload);
      
      const response = await createProductionCycle(payload);
      console.log('Response:', response);
      
      onCycleCreated(response.data);
      onClose();
    } catch (err) {
      console.error('Full error object:', err);
      console.error('Error response data:', err.response?.data);
      
      let errorMessage = 'Failed to create cycle';
      
      if (err.response?.data?.detail) {
        errorMessage = err.response.data.detail;
      } else if (Array.isArray(err.response?.data)) {
        errorMessage = err.response.data[0]?.msg || errorMessage;
      } else if (typeof err.response?.data === 'string') {
        errorMessage = err.response.data;
      }
      
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <h2>Start New Production Cycle</h2>
        
        {error && <div className="error-message">{error}</div>}
        
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Cycle Number</label>
            <input
              type="number"
              name="cycle_number"
              value={formData.cycle_number}
              onChange={handleChange}
              min="1"
              required
            />
          </div>

          <div className="form-group">
            <label>Expected Yield (kg)</label>
            <input
              type="number"
              name="expected_yield"
              value={formData.expected_yield}
              onChange={handleChange}
              min="1"
              max="1000"
              step="0.1"
              required
            />
          </div>

          <div className="form-actions">
            <button type="submit" disabled={loading} className="btn-primary">
              {loading ? 'Creating...' : 'Create Cycle'}
            </button>
            <button type="button" onClick={onClose} className="btn-secondary">
              Cancel
            </button>
          </div>
        </form>
      </div>

      <style>{`
        .modal-overlay {
          position: fixed;
          top: 0;
          left: 0;
          right: 0;
          bottom: 0;
          background: rgba(0, 0, 0, 0.5);
          display: flex;
          justify-content: center;
          align-items: center;
          z-index: 1000;
        }

        .modal-content {
          background: white;
          padding: 2rem;
          border-radius: 8px;
          width: 90%;
          max-width: 500px;
          box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }

        .modal-content h2 {
          margin-top: 0;
          color: #0E4C36;
          margin-bottom: 1.5rem;
        }

        .form-group {
          margin-bottom: 1rem;
        }

        .form-group label {
          display: block;
          margin-bottom: 0.5rem;
          font-weight: 500;
          color: #333;
        }

        .form-group input,
        .form-group select {
          width: 100%;
          padding: 0.75rem;
          border: 1px solid #ddd;
          border-radius: 4px;
          font-size: 1rem;
          box-sizing: border-box;
        }

        .form-group input:focus,
        .form-group select:focus {
          outline: none;
          border-color: #0E4C36;
          box-shadow: 0 0 0 3px rgba(14, 76, 54, 0.1);
        }

        .error-message {
          background: #fee;
          color: #c00;
          padding: 0.75rem;
          border-radius: 4px;
          margin-bottom: 1rem;
        }

        .form-actions {
          display: flex;
          gap: 1rem;
          margin-top: 1.5rem;
        }

        .btn-primary, .btn-secondary {
          flex: 1;
          padding: 0.75rem;
          border: none;
          border-radius: 4px;
          font-size: 1rem;
          cursor: pointer;
          font-weight: 500;
          transition: all 0.2s;
        }

        .btn-primary {
          background: #0E4C36;
          color: white;
        }

        .btn-primary:hover:not(:disabled) {
          background: #0a3428;
        }

        .btn-primary:disabled {
          background: #ccc;
          cursor: not-allowed;
        }

        .btn-secondary {
          background: #f0f0f0;
          color: #333;
        }

        .btn-secondary:hover {
          background: #e0e0e0;
        }
      `}</style>
    </div>
  );
}
