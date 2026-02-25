// ResultsDashboard.jsx — Full-width grid showing agent output across formats and audiences.
import { useState } from "react";
import "./ResultsDashboard.css";

const FORMATS = [
  { key: "formatted_emails", label: "Emails", icon: "M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" },
  { key: "formatted_social", label: "Social Posts", icon: "M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z" },
  { key: "formatted_investor_updates", label: "Investor Updates", icon: "M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" },
];

const AUDIENCES = [
  { key: "customers", label: "Customers", color: "#4f6d9b" },
  { key: "partners", label: "Partners", color: "#6b7b5e" },
  { key: "community", label: "Community", color: "#8b6b8a" },
  { key: "investors", label: "Investors", color: "#4a7a6a" },
];

function Ico({ d }) {
  return (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor"
         strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
  );
}

export default function ResultsDashboard({ data, topic }) {
  const [activeFormat, setActiveFormat] = useState("formatted_emails");
  const [expandedAudience, setExpandedAudience] = useState(null);

  return (
    <div className="dash">
      {/* Topic + Core Insight banner */}
      <section className="dash__insight">
        <div className="dash__insight-inner">
          <div className="dash__topic-row">
            <span className="dash__topic-label">Your topic</span>
            <p className="dash__topic-text">{topic}</p>
          </div>
          <div className="dash__core">
            <div className="dash__core-badge">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                   strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <path d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
              </svg>
              Core Insight
            </div>
            <pre className="dash__core-text">{data.core_insight}</pre>
          </div>
        </div>
      </section>

      {/* Format tabs */}
      <nav className="dash__nav">
        {FORMATS.map((f) => (
          <button key={f.key}
            className={`dash__nav-btn ${activeFormat === f.key ? "dash__nav-btn--active" : ""}`}
            onClick={() => setActiveFormat(f.key)}>
            <Ico d={f.icon} />
            {f.label}
          </button>
        ))}
      </nav>

      {/* Audience cards grid */}
      <section className="dash__grid">
        {AUDIENCES.map((a) => {
          const isOpen = expandedAudience === a.key;
          return (
            <article key={a.key} className={`dash__card ${isOpen ? "dash__card--expanded" : ""}`}>
              <button className="dash__card-header" onClick={() => setExpandedAudience(isOpen ? null : a.key)}>
                <span className="dash__card-dot" style={{ background: a.color }} />
                <span className="dash__card-label">{a.label}</span>
                <svg className={`dash__card-chevron ${isOpen ? "dash__card-chevron--open" : ""}`}
                     width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                     strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                  <polyline points="6 9 12 15 18 9" />
                </svg>
              </button>
              {/* Raw audience message (collapsible) */}
              {isOpen && (
                <div className="dash__card-raw">
                  <span className="dash__card-raw-label">Raw audience message</span>
                  <pre className="dash__card-raw-text">{data[a.key]}</pre>
                </div>
              )}
              {/* Formatted output (always visible) */}
              <div className="dash__card-body">
                <pre className="dash__card-text">{extractAudienceSection(data[activeFormat], a.label, a.key)}</pre>
              </div>
            </article>
          );
        })}
      </section>
    </div>
  );
}

// The formatted outputs contain sections delimited by audience headers.
// This extracts the section for a specific audience.
function extractAudienceSection(formatted, label, key) {
  if (!formatted) return "";
  // Look for patterns like "══ DESIGNERS (" or similar delimiters
  const upperKey = key.toUpperCase();
  const regex = new RegExp(`══\\s*${upperKey}\\s*\\([^)]*\\)\\s*══\\n\\n([\\s\\S]*?)(?=\\n\\n\\n══|$)`);
  const match = formatted.match(regex);
  return match ? match[1].trim() : formatted;
}
