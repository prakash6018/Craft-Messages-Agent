// LoadingOverlay.jsx — Immersive "crafting" experience while the pipeline runs.
import { useState, useEffect } from "react";
import "./LoadingOverlay.css";

const STAGES = [
  { icon: "gather", label: "Gathering context", detail: "Pulling brand voice, past campaigns & market intel" },
  { icon: "spark",  label: "Distilling insight", detail: "Finding the single idea that connects everything" },
  { icon: "split",  label: "Tailoring for audiences", detail: "Customers, Partners, Community & Investors" },
  { icon: "format", label: "Polishing formats", detail: "Emails, social posts & investor updates" },
];

export default function LoadingOverlay() {
  const [active, setActive] = useState(0);

  useEffect(() => {
    const id = setInterval(() => {
      setActive((p) => (p < STAGES.length - 1 ? p + 1 : p));
    }, 3200);
    return () => clearInterval(id);
  }, []);

  return (
    <div className="lo">
      {/* Ambient background */}
      <div className="lo__bg">
        <div className="lo__orb lo__orb--1" />
        <div className="lo__orb lo__orb--2" />
        <div className="lo__orb lo__orb--3" />
      </div>

      <div className="lo__content">
        {/* Animated icon */}
        <div className="lo__icon-wrap">
          <StageIcon stage={STAGES[active].icon} />
        </div>

        <p className="lo__tagline">Crafting your messages</p>

        {/* Stage timeline */}
        <div className="lo__timeline">
          {STAGES.map((s, i) => {
            const state = i < active ? "done" : i === active ? "active" : "pending";
            return (
              <div key={i} className={`lo__stage lo__stage--${state}`}>
                <div className="lo__stage-indicator">
                  {state === "done" ? (
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round">
                      <polyline points="20 6 9 17 4 12" />
                    </svg>
                  ) : (
                    <span className="lo__stage-num">{i + 1}</span>
                  )}
                </div>
                <div className="lo__stage-text">
                  <span className="lo__stage-label">{s.label}</span>
                  <span className="lo__stage-detail">{s.detail}</span>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}

function StageIcon({ stage }) {
  const common = { width: 48, height: 48, viewBox: "0 0 48 48", fill: "none", stroke: "currentColor", strokeWidth: 1.5, strokeLinecap: "round", strokeLinejoin: "round" };
  switch (stage) {
    case "gather":
      return <svg {...common}><circle cx="24" cy="24" r="16" strokeDasharray="4 4" /><circle cx="24" cy="24" r="6" /><line x1="24" y1="8" x2="24" y2="18" /><line x1="24" y1="30" x2="24" y2="40" /><line x1="8" y1="24" x2="18" y2="24" /><line x1="30" y1="24" x2="40" y2="24" /></svg>;
    case "spark":
      return <svg {...common}><path d="M24 6 L27 18 L39 18 L29 26 L33 38 L24 30 L15 38 L19 26 L9 18 L21 18 Z" /></svg>;
    case "split":
      return <svg {...common}><circle cx="16" cy="16" r="6" /><circle cx="32" cy="16" r="6" /><circle cx="16" cy="32" r="6" /><circle cx="32" cy="32" r="6" /><line x1="24" y1="10" x2="24" y2="38" strokeDasharray="2 3" /><line x1="10" y1="24" x2="38" y2="24" strokeDasharray="2 3" /></svg>;
    case "format":
      return <svg {...common}><rect x="10" y="8" width="28" height="32" rx="3" /><line x1="16" y1="16" x2="32" y2="16" /><line x1="16" y1="22" x2="28" y2="22" /><line x1="16" y1="28" x2="30" y2="28" /><line x1="16" y1="34" x2="24" y2="34" /></svg>;
    default:
      return null;
  }
}
