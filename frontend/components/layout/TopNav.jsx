'use client';

import { Icons } from '../ui/Icons';

const TABS = [
  { id: 'dashboard', label: 'Overview',       Icon: Icons.Dashboard },
  { id: 'analyze',   label: 'Analyze',         Icon: Icons.Zap        },
  { id: 'models',    label: 'Models',           Icon: Icons.Scale      },
  { id: 'savings',   label: 'Savings',          Icon: Icons.Sparkles   },
];

export default function TopNav({ activeTab, setActiveTab }) {
  return (
    <header style={{
      position: 'sticky', top: 0, zIndex: 50,
      background: 'rgba(5,7,15,0.85)',
      backdropFilter: 'blur(24px)',
      WebkitBackdropFilter: 'blur(24px)',
      borderBottom: '1px solid rgba(255,255,255,0.07)',
    }}>
      <div style={{ maxWidth: '1400px', margin: '0 auto', padding: '0 24px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0', height: '64px' }}>

          {/* Logo */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginRight: '40px', flexShrink: 0 }}>
            {/* Logo mark */}
            <div style={{
              width: '36px', height: '36px',
              background: 'linear-gradient(135deg, #7c3aed, #4f46e5)',
              borderRadius: '10px',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              boxShadow: '0 0 20px rgba(124,58,237,0.4)',
              flexShrink: 0,
            }}>
              <svg width="18" height="18" viewBox="0 0 20 20" fill="none">
                <circle cx="10" cy="10" r="7" stroke="white" strokeWidth="1.5" strokeOpacity="0.5" />
                <circle cx="10" cy="10" r="3" fill="white" />
                <path d="M10 3v2M10 15v2M3 10h2M15 10h2" stroke="white" strokeWidth="1.5" strokeLinecap="round" strokeOpacity="0.7" />
              </svg>
            </div>
            <div>
              <div style={{ fontSize: '15px', fontWeight: '700', color: '#f1f5f9', letterSpacing: '-0.3px', lineHeight: 1.2 }}>
                TokenSight
              </div>
              <div style={{ fontSize: '11px', color: '#475569', fontWeight: '500', letterSpacing: '0.3px' }}>
                AI Analytics
              </div>
            </div>
          </div>

          {/* Nav tabs */}
          <nav style={{ display: 'flex', alignItems: 'center', gap: '2px', flex: 1 }}>
            {TABS.map(({ id, label, Icon }) => {
              const isActive = activeTab === id;
              return (
                <button
                  key={id}
                  onClick={() => setActiveTab(id)}
                  style={{
                    display: 'flex', alignItems: 'center', gap: '8px',
                    padding: '8px 16px',
                    borderRadius: '8px',
                    border: 'none',
                    cursor: 'pointer',
                    fontSize: '14px',
                    fontWeight: isActive ? '600' : '500',
                    fontFamily: 'inherit',
                    color: isActive ? '#fff' : '#64748b',
                    background: isActive ? 'rgba(124,58,237,0.18)' : 'transparent',
                    transition: 'all 0.2s ease',
                    position: 'relative',
                  }}
                  onMouseEnter={(e) => {
                    if (!isActive) {
                      e.currentTarget.style.color = '#94a3b8';
                      e.currentTarget.style.background = 'rgba(255,255,255,0.04)';
                    }
                  }}
                  onMouseLeave={(e) => {
                    if (!isActive) {
                      e.currentTarget.style.color = '#64748b';
                      e.currentTarget.style.background = 'transparent';
                    }
                  }}
                >
                  <Icon width={16} height={16} style={{ color: isActive ? '#a78bfa' : 'currentColor' }} />
                  {label}
                  {isActive && (
                    <span style={{
                      position: 'absolute', bottom: '-1px', left: '50%',
                      transform: 'translateX(-50%)',
                      width: '60%', height: '2px',
                      background: 'linear-gradient(90deg, #7c3aed, #818cf8)',
                      borderRadius: '2px 2px 0 0',
                    }} />
                  )}
                </button>
              );
            })}
          </nav>

          {/* Right side status */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '16px', flexShrink: 0 }}>
            {/* Live indicator */}
            <div style={{ display: 'flex', alignItems: 'center', gap: '7px' }}>
              <div style={{
                width: '7px', height: '7px', borderRadius: '50%',
                background: '#10b981',
                boxShadow: '0 0 8px rgba(16,185,129,0.6)',
                animation: 'pulse 2s ease-in-out infinite',
              }} />
              <span style={{ fontSize: '12px', color: '#475569', fontWeight: '500' }}>Live</span>
            </div>

            {/* Baseline badge */}
            <div style={{
              display: 'flex', alignItems: 'center', gap: '6px',
              padding: '5px 10px',
              background: 'rgba(124,58,237,0.1)',
              border: '1px solid rgba(124,58,237,0.25)',
              borderRadius: '20px',
            }}>
              <Icons.Token width={12} height={12} style={{ color: '#a78bfa' }} />
              <span style={{ fontSize: '11px', color: '#a78bfa', fontWeight: '600' }}>GPT-4 Turbo baseline</span>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}
