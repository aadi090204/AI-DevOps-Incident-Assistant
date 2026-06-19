import { useState } from "react";
import "./App.css";

const API_BASE_URL = "http://127.0.0.1:8000";

const sampleLogs = `connect() failed (111: Connection refused) while connecting to upstream, upstream: "http://172.18.0.5:3000/", host: "example.com", request: "GET / HTTP/1.1", status: 502`;

function App() {
  const [incidentType, setIncidentType] = useState("Nginx");
  const [logs, setLogs] = useState("");
  const [analysis, setAnalysis] = useState("");
  const [ruleFindings, setRuleFindings] = useState([]);
  const [loading, setLoading] = useState(false);
  const [statusMessage, setStatusMessage] = useState("");

  const handleAnalyze = async () => {
    if (!logs.trim() || logs.trim().length < 10) {
      setStatusMessage("Please paste at least 10 characters of logs or incident notes.");
      return;
    }

    setLoading(true);
    setStatusMessage("");
    setAnalysis("");
    setRuleFindings([]);

    try {
      const response = await fetch(`${API_BASE_URL}/analyze`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          incident_type: incidentType,
          logs: logs
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Incident analysis failed.");
      }

      setAnalysis(data.analysis);
      setRuleFindings(data.rule_based_findings || []);
      setStatusMessage("Incident analysis completed successfully.");
    } catch (error) {
      setStatusMessage(error.message);
    } finally {
      setLoading(false);
    }
  };

  const handleUseSample = () => {
    setIncidentType("Nginx");
    setLogs(sampleLogs);
    setAnalysis("");
    setRuleFindings([]);
    setStatusMessage("Sample Nginx 502 incident loaded.");
  };

  const handleClear = () => {
    setIncidentType("Unknown");
    setLogs("");
    setAnalysis("");
    setRuleFindings([]);
    setStatusMessage("");
  };

  return (
    <main className="app-container">
      <section className="hero-section">
        <p className="eyebrow">AI DevOps Assistant</p>
        <h1>AI DevOps Incident Assistant</h1>
        <p className="subtitle">
          Paste Docker, Nginx, Linux, CI/CD, or deployment logs and get an
          AI-assisted incident summary, likely root cause, safe debugging
          commands, resolution checklist, and prevention recommendations.
        </p>
      </section>

      <section className="grid-layout">
        <section className="card input-card">
          <h2>Analyze Incident Logs</h2>
          <p className="section-text">
            Select an incident category and paste the relevant logs, error
            messages, or deployment notes.
          </p>

          <label htmlFor="incident-type">Incident Type</label>
          <select
            id="incident-type"
            value={incidentType}
            onChange={(event) => setIncidentType(event.target.value)}
          >
            <option value="Nginx">Nginx</option>
            <option value="Docker">Docker</option>
            <option value="CI/CD">CI/CD</option>
            <option value="Linux">Linux</option>
            <option value="Database">Database</option>
            <option value="Security">Security</option>
            <option value="Unknown">Unknown</option>
          </select>

          <label htmlFor="logs">Logs / Incident Notes</label>
          <textarea
            id="logs"
            value={logs}
            onChange={(event) => setLogs(event.target.value)}
            placeholder="Paste logs here..."
            rows="12"
          />

          <div className="button-row">
            <button onClick={handleAnalyze} disabled={loading}>
              Analyze Incident
            </button>
            <button className="secondary-button" onClick={handleUseSample}>
              Use Sample
            </button>
            <button className="danger-button" onClick={handleClear}>
              Clear
            </button>
          </div>

          {loading && <p className="loading">Analyzing incident...</p>}
          {statusMessage && <p className="status">{statusMessage}</p>}
        </section>

        <aside className="card guide-card">
          <h2>What This Tool Checks</h2>

          <div className="guide-item">
            <span>502 / 504</span>
            <p>Upstream failure, backend timeout, or reverse proxy issue.</p>
          </div>

          <div className="guide-item">
            <span>Connection Refused</span>
            <p>Backend service down, wrong port, or container unreachable.</p>
          </div>

          <div className="guide-item">
            <span>Docker Restarts</span>
            <p>Application crash, missing env variables, or startup failure.</p>
          </div>

          <div className="guide-item">
            <span>Suspicious Paths</span>
            <p>Bot scans for .env, .git, wp-login, or xmlrpc endpoints.</p>
          </div>
        </aside>
      </section>

      {ruleFindings.length > 0 && (
        <section className="card result-card">
          <h2>Rule-Based Findings</h2>
          <ul className="findings-list">
            {ruleFindings.map((finding, index) => (
              <li key={index}>{finding}</li>
            ))}
          </ul>
        </section>
      )}

      {analysis && (
        <section className="card result-card">
          <h2>AI Incident Analysis</h2>
          <div className="result-box">{analysis}</div>
        </section>
      )}
    </main>
  );
}

export default App;