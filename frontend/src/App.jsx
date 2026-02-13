import React, { useState } from 'react';

const COLORS = ['Red', 'Blue', 'Green', 'Yellow', 'Black', 'White', 'Purple', 'Orange', 'Grey', 'Navy'];
const MATERIALS = ['Cotton', 'Polyester', 'Wool', 'Silk', 'Linen', 'Denim', 'Leather'];
const STYLES = ['Casual', 'Formal', 'Sporty', 'Business', 'Vintage', 'Streetwear'];
const OCCASIONS = ['Wedding', 'Gym', 'Office', 'Party', 'Beach', 'Hiking'];

function App() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [formData, setFormData] = useState({
    color1: 'Black',
    material1: 'Cotton',
    style1: 'Casual',
    color2: 'White',
    material2: 'Denim',
    style2: 'Casual',
    occasion: 'Office'
  });

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleDiagnose = async () => {
    setLoading(true);
    setResult(null);
    try {
      const response = await fetch('/diagnose', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Diagnosis failed');
      }

      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
      alert(`Error: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard">
      <header>
        <div>
          <h1>Mismatch Alpha</h1>
          <p style={{ color: 'var(--text-muted)' }}>AI-Powered Outfit Diagnosis System</p>
        </div>
        <div className="btn btn-primary">My Wardrobe</div>
      </header>

      <div className="grid">
        <div className="card">
          <h2>Outfit Diagnosis</h2>
          <p style={{ color: 'var(--text-muted)', marginBottom: '1.5rem' }}>
            Select two items to check if they are a good match.
          </p>

          <div className="diagnosis-form">
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
              <div className="item-section">
                <h3 style={{ fontSize: '1rem', marginBottom: '1rem', color: 'var(--primary)' }}>Item 1 (Top)</h3>
                <div className="form-group">
                  <label>Color</label>
                  <select name="color1" value={formData.color1} onChange={handleChange}>
                    {COLORS.map(c => <option key={c} value={c}>{c}</option>)}
                  </select>
                </div>
                <div className="form-group" style={{ marginTop: '1rem' }}>
                  <label>Material</label>
                  <select name="material1" value={formData.material1} onChange={handleChange}>
                    {MATERIALS.map(m => <option key={m} value={m}>{m}</option>)}
                  </select>
                </div>
                <div className="form-group" style={{ marginTop: '1rem' }}>
                  <label>Style</label>
                  <select name="style1" value={formData.style1} onChange={handleChange}>
                    {STYLES.map(s => <option key={s} value={s}>{s}</option>)}
                  </select>
                </div>
              </div>

              <div className="item-section">
                <h3 style={{ fontSize: '1rem', marginBottom: '1rem', color: 'var(--accent)' }}>Item 2 (Bottom)</h3>
                <div className="form-group">
                  <label>Color</label>
                  <select name="color2" value={formData.color2} onChange={handleChange}>
                    {COLORS.map(c => <option key={c} value={c}>{c}</option>)}
                  </select>
                </div>
                <div className="form-group" style={{ marginTop: '1rem' }}>
                  <label>Material</label>
                  <select name="material2" value={formData.material2} onChange={handleChange}>
                    {MATERIALS.map(m => <option key={m} value={m}>{m}</option>)}
                  </select>
                </div>
                <div className="form-group" style={{ marginTop: '1rem' }}>
                  <label>Style</label>
                  <select name="style2" value={formData.style2} onChange={handleChange}>
                    {STYLES.map(s => <option key={s} value={s}>{s}</option>)}
                  </select>
                </div>
              </div>
            </div>

            <div className="form-group">
              <label>Occasion</label>
              <select name="occasion" value={formData.occasion} onChange={handleChange}>
                {OCCASIONS.map(o => <option key={o} value={o}>{o}</option>)}
              </select>
            </div>

            <button
              className="btn btn-primary"
              onClick={handleDiagnose}
              disabled={loading}
              style={{ marginTop: '1rem' }}
            >
              {loading ? 'Analyzing...' : 'Diagnose Match'}
            </button>
          </div>

          {result && (
            <div className={`result ${result.is_match ? 'match' : 'mismatch'}`}>
              <h3>{result.diagnosis}</h3>
              <p>Match Score: {(result.match_score * 100).toFixed(0)}%</p>
            </div>
          )}
        </div>

        <div className="card">
          <h2>ML Insights</h2>
          <div style={{ marginTop: '1.5rem', display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div style={{ padding: '1rem', background: 'rgba(255,255,255,0.05)', borderRadius: '1rem' }}>
              <h4 style={{ color: 'var(--primary)' }}>Style Consistency</h4>
              <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>
                Casual and Formal styles usually result in a mismatch diagnosis.
              </p>
            </div>
            <div style={{ padding: '1rem', background: 'rgba(255,255,255,0.05)', borderRadius: '1rem' }}>
              <h4 style={{ color: 'var(--accent)' }}>Color Harmony</h4>
              <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>
                Black and White are universal matchers in our model.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
