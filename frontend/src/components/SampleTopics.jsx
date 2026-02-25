// SampleTopics.jsx — Quick-start cards
import "./SampleTopics.css";

const TOPIC_META = {
  data_gap: {
    label: "The Data Gap",
    desc: "First-party intent data before a customer walks in.",
    icon: "M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10",
  },
  product_launch: {
    label: "Product Launch",
    desc: "An AI-powered co-pilot for customers.",
    icon: "M13 10V3L4 14h7v7l9-11h-7z",
  },
  partner_first: {
    label: "Partner-First",
    desc: "The personal moment with a partner is sacred.",
    icon: "M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-4 0h4",
  },
};

export default function SampleTopics({ samples, onSelect, disabled }) {
  if (!samples || Object.keys(samples).length === 0) return null;

  return (
    <div className="samples">
      <p className="samples__label">or try a sample</p>
      <div className="samples__row">
        {Object.entries(samples).map(([key, text]) => {
          const m = TOPIC_META[key] || { label: key, desc: "", icon: "" };
          return (
            <button key={key} className="samples__chip" onClick={() => onSelect(text)}
              disabled={disabled} title={text}>
              {m.icon && (
                <svg className="samples__chip-icon" width="16" height="16" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                  <path d={m.icon} />
                </svg>
              )}
              <span className="samples__chip-text">
                <strong>{m.label}</strong>
                <span>{m.desc}</span>
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
}
