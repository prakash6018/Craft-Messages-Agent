// Header.jsx — Floating glassmorphic capsule nav
import "./Header.css";

export default function Header({ onNewTopic }) {
  return (
    <header className="header">
      <nav className="header__capsule">
        <div className="header__brand">
          <div className="header__logo">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
              <path d="M12 2L2 7l10 5 10-5-10-5z" fill="url(#logo-g1)" />
              <path d="M2 17l10 5 10-5" stroke="url(#logo-g2)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
              <path d="M2 12l10 5 10-5" stroke="url(#logo-g2)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" opacity="0.6" />
              <defs>
                <linearGradient id="logo-g1" x1="2" y1="2" x2="22" y2="12">
                  <stop stopColor="#3a5278" />
                  <stop offset="1" stopColor="#6b8bbf" />
                </linearGradient>
                <linearGradient id="logo-g2" x1="2" y1="12" x2="22" y2="22">
                  <stop stopColor="#3a5278" />
                  <stop offset="1" stopColor="#6b8bbf" />
                </linearGradient>
              </defs>
            </svg>
          </div>
          <span className="header__name">Messaging Agent</span>
        </div>

        <div className="header__center">
          <span className="header__dot" />
          <span className="header__label">Messaging Agent</span>
        </div>

        <div className="header__right">
          {onNewTopic ? (
            <button className="header__action" onClick={onNewTopic}>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                   strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="12" y1="5" x2="12" y2="19" />
                <line x1="5" y1="12" x2="19" y2="12" />
              </svg>
              New
            </button>
          ) : (
            <div className="header__live">
              <span className="header__live-dot" />
              Ready
            </div>
          )}
        </div>
      </nav>
    </header>
  );
}
