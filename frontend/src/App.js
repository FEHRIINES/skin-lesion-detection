import React, { useState, useCallback } from 'react';
import axios from 'axios';

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const onFileChange = (event) => {
    const file = event.target.files[0];
    if (file) {
      setSelectedFile(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
      };
      reader.readAsDataURL(file);
      setResult(null);
      setError(null);
    }
  };

  const handleSubmit = async () => {
    if (!selectedFile) {
      setError('Veuillez sélectionner une image');
      return;
    }

    setLoading(true);
    setError(null);

    const formData = new FormData();
    formData.append('image', selectedFile);

    try {
      const response = await axios.post('http://localhost:5000/predict', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      setResult(response.data);
    } catch (err) {
      setError('Erreur lors de la prédiction: ' + (err.response?.data?.error || err.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif' }}>
      <h1>🩺 Skin Lesion Detection</h1>
      <p>Système d'aide à la détection des lésions cutanées</p>
      
      <div style={{ border: '2px dashed #ccc', padding: '20px', margin: '20px 0', textAlign: 'center' }}>
        <input type="file" accept="image/*" onChange={onFileChange} />
        {preview && (
          <div style={{ marginTop: '20px' }}>
            <img src={preview} alt="Preview" style={{ maxWidth: '300px', maxHeight: '300px' }} />
          </div>
        )}
      </div>

      {selectedFile && !result && (
        <button 
          onClick={handleSubmit} 
          disabled={loading}
          style={{
            padding: '10px 20px',
            fontSize: '16px',
            backgroundColor: '#007bff',
            color: 'white',
            border: 'none',
            borderRadius: '5px',
            cursor: 'pointer'
          }}
        >
          {loading ? 'Analyse en cours...' : 'Analyser l\'image'}
        </button>
      )}

      {error && (
        <div style={{ marginTop: '20px', padding: '10px', backgroundColor: '#ffebee', color: '#c62828', borderRadius: '5px' }}>
          ❌ {error}
        </div>
      )}

      {result && (
        <div style={{ marginTop: '20px', padding: '20px', backgroundColor: '#e8f5e9', borderRadius: '10px' }}>
          <h2>📊 Résultat de l'analyse</h2>
          <p><strong>Lésion:</strong> {result.prediction?.class_name}</p>
          <p><strong>Type:</strong> {result.prediction?.type}</p>
          <p><strong>Risque:</strong> {result.prediction?.risk_level}</p>
          <p><strong>Confiance:</strong> {result.prediction?.confidence}%</p>
          <p><strong>Description:</strong> {result.prediction?.description}</p>
          
          <h3>Recommandations:</h3>
          <ul>
            {result.recommendations?.map((rec, idx) => (
              <li key={idx}><strong>{rec.priority}:</strong> {rec.action}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default App;