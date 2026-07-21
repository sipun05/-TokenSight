'use client';

import { useState } from 'react';
import TopNav from '../components/layout/TopNav';
import TokenDashboard from '../components/token/TokenDashboard';
import AnalysisPanel from '../components/analysis/AnalysisPanel';
import ModelComparison from '../components/token/ModelComparison';
import RecommendationsPanel from '../components/token/RecommendationsPanel';

export default function Home() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [lastSessionId, setLastSessionId] = useState(null);

  return (
    <div style={{ minHeight: '100vh', background: '#05070f' }}>
      {/* Ambient background mesh */}
      <div style={{
        position: 'fixed', inset: 0, pointerEvents: 'none', zIndex: 0,
        background: `
          radial-gradient(ellipse 70% 50% at 15% -10%, rgba(124,58,237,0.10) 0%, transparent 60%),
          radial-gradient(ellipse 60% 40% at 85% 110%, rgba(79,70,229,0.08) 0%, transparent 60%),
          radial-gradient(ellipse 40% 30% at 50% 50%, rgba(16,185,129,0.04) 0%, transparent 70%)
        `,
      }} />

      <div style={{ position: 'relative', zIndex: 1 }}>
        <TopNav activeTab={activeTab} setActiveTab={setActiveTab} />

        <main style={{ maxWidth: '1400px', margin: '0 auto', padding: '32px 24px 80px' }}>
          {activeTab === 'dashboard' && <TokenDashboard />}
          {activeTab === 'analyze'   && <AnalysisPanel onSessionComplete={setLastSessionId} />}
          {activeTab === 'models'    && <ModelComparison />}
          {activeTab === 'savings'   && <RecommendationsPanel sessionId={lastSessionId} />}
        </main>
      </div>
    </div>
  );
}
