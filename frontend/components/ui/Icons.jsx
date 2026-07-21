// Custom SVG icon set for TokenSight — consistent 20×20 viewBox
export const Icons = {
  Dashboard: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <rect x="2" y="2" width="7" height="7" rx="1.5" />
      <rect x="11" y="2" width="7" height="7" rx="1.5" />
      <rect x="2" y="11" width="7" height="7" rx="1.5" />
      <rect x="11" y="11" width="7" height="7" rx="1.5" />
    </svg>
  ),
  Zap: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M11 2L4 11h6l-1 7 7-9h-6l1-7z" />
    </svg>
  ),
  Scale: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M10 3v14M5 17h10" />
      <path d="M3 7l2 4c0 1.1.9 2 2 2s2-.9 2-2L7 7H3z" />
      <path d="M13 7l2 4c0 1.1.9 2 2 2s2-.9 2-2L17 7h-4z" />
      <path d="M3 7h4M13 7h4" />
    </svg>
  ),
  Sparkles: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M10 2l1.5 4.5L16 8l-4.5 1.5L10 14l-1.5-4.5L4 8l4.5-1.5L10 2z" />
      <path d="M16 14l.75 2.25L19 17l-2.25.75L16 20l-.75-2.25L13 17l2.25-.75L16 14z" />
      <path d="M4 2l.5 1.5L6 4l-1.5.5L4 6l-.5-1.5L2 4l1.5-.5L4 2z" />
    </svg>
  ),
  TrendUp: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <polyline points="2,14 7,9 11,12 18,5" />
      <polyline points="14,5 18,5 18,9" />
    </svg>
  ),
  Coins: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <circle cx="8" cy="8" r="5" />
      <path d="M13 3a5 5 0 1 1 0 10" />
      <path d="M8 6v4M7 8h2" />
    </svg>
  ),
  ArrowRight: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M4 10h12M12 6l4 4-4 4" />
    </svg>
  ),
  Check: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <polyline points="4,10 8,14 16,6" />
    </svg>
  ),
  ChevronDown: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <polyline points="5,8 10,13 15,8" />
    </svg>
  ),
  ChevronUp: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <polyline points="5,13 10,8 15,13" />
    </svg>
  ),
  Loader: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round">
      <circle cx="10" cy="10" r="7" strokeOpacity="0.25" />
      <path d="M10 3a7 7 0 0 1 7 7" />
    </svg>
  ),
  Warning: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M10 2L2 17h16L10 2z" />
      <line x1="10" y1="9" x2="10" y2="12" />
      <circle cx="10" cy="15" r="0.5" fill="currentColor" />
    </svg>
  ),
  Document: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M12 2H5a1 1 0 0 0-1 1v14a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1V6l-4-4z" />
      <polyline points="12,2 12,6 16,6" />
      <line x1="7" y1="9" x2="13" y2="9" />
      <line x1="7" y1="12" x2="13" y2="12" />
      <line x1="7" y1="15" x2="10" y2="15" />
    </svg>
  ),
  Brain: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M10 3c-1.5 0-3 1-3 2.5 0 .5.1 1 .4 1.4C6.6 7.3 6 8.1 6 9c0 .6.2 1.2.6 1.6C6 11.2 5.5 12 5.5 13c0 1.4 1.1 2.5 2.5 2.5.3 0 .7-.1 1-.2.5.4 1.1.7 2 .7s1.5-.3 2-.7c.3.1.7.2 1 .2 1.4 0 2.5-1.1 2.5-2.5 0-1-.5-1.8-1.1-2.4.4-.4.6-1 .6-1.6 0-.9-.6-1.7-1.4-2.1.3-.4.4-.9.4-1.4C15 4 13.5 3 12 3c-.5 0-1 .1-1.5.4C10.1 3.1 9.6 3 9 3" />
    </svg>
  ),
  Settings: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <circle cx="10" cy="10" r="2.5" />
      <path d="M10 2v2M10 16v2M2 10h2M16 10h2M4.22 4.22l1.42 1.42M14.36 14.36l1.42 1.42M4.22 15.78l1.42-1.42M14.36 5.64l1.42-1.42" />
    </svg>
  ),
  Fire: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M10 2c0 0-5 4-5 8.5a5 5 0 0 0 10 0c0-2-1-3.5-1-3.5s-1 1.5-2 1.5c0-2-1-4-2-6.5z" />
    </svg>
  ),
  Token: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <circle cx="10" cy="10" r="8" />
      <path d="M7 10h6M10 7v6" />
      <circle cx="10" cy="10" r="3" />
    </svg>
  ),
  Robot: (p) => (
    <svg {...p} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <rect x="4" y="7" width="12" height="9" rx="2" />
      <circle cx="8" cy="11" r="1.5" />
      <circle cx="12" cy="11" r="1.5" />
      <path d="M10 2v3M8 16v2M12 16v2" />
      <line x1="7" y1="7" x2="7" y2="5" strokeOpacity="0.5" />
      <line x1="13" y1="7" x2="13" y2="5" strokeOpacity="0.5" />
    </svg>
  ),
};
