import React, { useState } from 'react';
import './ImageUpload.css';

export default function ImageUpload({ onImageUpload, maxSize = 5242880, allowedTypes = ['image/jpeg', 'image/png', 'image/webp'] }) {
  const [preview, setPreview] = useState(null);
  const [fileName, setFileName] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState('');

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setError('');
    setSuccess('');

    // Validate file type
    if (!allowedTypes.includes(file.type)) {
      setError('Invalid file type. Please upload JPG, PNG, or WebP only.');
      return;
    }

    // Validate file size
    if (file.size > maxSize) {
      setError(`File is too large. Maximum size is ${(maxSize / 1024 / 1024).toFixed(1)}MB`);
      return;
    }

    // Create preview
    const reader = new FileReader();
    reader.onload = (event) => {
      setPreview(event.target.result);
      setFileName(file.name);
    };
    reader.readAsDataURL(file);
  };

  const handleUpload = async () => {
    if (!preview) {
      setError('Please select an image first');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const formData = new FormData();
      const fileInput = document.getElementById('file-input');
      formData.append('file', fileInput.files[0]);

      // Call backend upload endpoint
      const response = await fetch('http://localhost:8000/api/upload', {
        method: 'POST',
        body: formData,
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('authToken')}`
        }
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Upload failed');
      }

      const data = await response.json();
      setSuccess('Image uploaded successfully!');
      
      // Callback to parent component
      if (onImageUpload) {
        onImageUpload(data.url || data.filename);
      }

      // Reset form
      setTimeout(() => {
        setPreview(null);
        setFileName('');
        setSuccess('');
      }, 2000);
    } catch (err) {
      setError(err.message || 'Upload failed. Is the backend running?');
      console.error('Upload error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleDragOver = (e) => {
    e.preventDefault();
    e.stopPropagation();
    e.currentTarget.classList.add('dragover');
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    e.stopPropagation();
    e.currentTarget.classList.remove('dragover');
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    e.currentTarget.classList.remove('dragover');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
      document.getElementById('file-input').files = files;
      const event = { target: { files } };
      handleFileSelect(event);
    }
  };

  return (
    <div className="image-upload-container">
      <div className="upload-section">
        {/* Preview */}
        {preview && (
          <div className="preview-section">
            <img src={preview} alt="Preview" className="preview-image" />
            <p className="file-name">{fileName}</p>
            <button 
              className="btn btn-clear"
              onClick={() => {
                setPreview(null);
                setFileName('');
                document.getElementById('file-input').value = '';
              }}
            >
              Change Image
            </button>
          </div>
        )}

        {/* Upload Area */}
        {!preview && (
          <div 
            className="drop-zone"
            onDragOver={handleDragOver}
            onDragLeave={handleDragLeave}
            onDrop={handleDrop}
          >
            <input
              id="file-input"
              type="file"
              accept="image/jpeg,image/png,image/webp"
              onChange={handleFileSelect}
              style={{ display: 'none' }}
            />
            <div className="drop-content">
              <div className="upload-icon">📸</div>
              <p className="upload-text">Drag image here or click to browse</p>
              <p className="upload-hint">JPG, PNG or WebP • Max 5MB</p>
            </div>
            <button
              className="btn btn-primary"
              onClick={() => document.getElementById('file-input').click()}
            >
              Select Image
            </button>
          </div>
        )}

        {/* Status Messages */}
        {error && <div className="error-message">❌ {error}</div>}
        {success && <div className="success-message">✓ {success}</div>}

        {/* Upload Button */}
        {preview && (
          <button
            className="btn btn-upload"
            onClick={handleUpload}
            disabled={loading}
          >
            {loading ? '⏳ Uploading...' : '📤 Upload Image'}
          </button>
        )}
      </div>
    </div>
  );
}
