import { useState } from 'react';
import './index.css';

function App() {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setResult(null);

    try {
      const response = await fetch('http://127.0.0.1:8000/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query }),
      });

      const data = await response.json();
      if (data.status === 'success') {
        setResult(data.data);
      } else {
        alert("Server returned an error");
      }
    } catch (error) {
      console.error("Error fetching data:", error);
      alert("Failed to connect to the backend server. Is FastAPI running?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header>
        <h1>VeriStack AI</h1>
        <p>Verified Technical Q&A and Fact-Checking Engine</p>
      </header>

      <form className="search-box" onSubmit={handleSearch}>
        <input 
          type="text" 
          placeholder="Ask a technical question..." 
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          disabled={loading}
        />
        <button type="submit" disabled={loading}>
          {loading ? 'Thinking...' : 'Verify'}
        </button>
      </form>

      {loading && (
        <div className="loading-state">
          <div className="spinner"></div>
          <p>Agents are planning, researching, extracting, and verifying...</p>
        </div>
      )}

      {result && !loading && (
        <div className="results-container">
          <div className="glass-card">
            <h2>
              ✨ Final Synthesized Answer 
              <span className="confidence-badge">Confidence: {(result.confidence * 100).toFixed(0)}%</span>
            </h2>
            <p className="final-answer">{result.answer}</p>
          </div>

          <div className="glass-card">
            <h2>🔍 Verified Claims Analysis</h2>
            <div className="claims-list">
              {result.verified_claims.map((vc, idx) => (
                <div key={idx} className={`claim-item ${vc.status}`}>
                  <p className="claim-text">{vc.claim}</p>
                  <div className="claim-meta">
                    <span style={{textTransform: 'uppercase', fontWeight: 600}}>Status: {vc.status}</span>
                    {vc.sources.length > 0 && (
                      <a href={vc.sources[0]} target="_blank" rel="noreferrer" className="source-link">View Source ↗</a>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
