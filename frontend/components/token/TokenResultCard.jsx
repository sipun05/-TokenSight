'use client';

import { Icons } from '../ui/Icons';

export default function TokenResultCard({ summary, sessionId }) {
  if (!summary) return null;
  const pct   = summary.savings_percentage || 0;
  const color = pct >= 70 ? '#10b981' : pct >= 40 ? '#f59e0b' : '#7c3aed';

  return (
    <div style={{
      background: 'linear-gradient(135deg, rgba(124,58,237,0.08) 0%, rgba(16,185,129,0.04) 100%)',
      border: '1px solid rgba(124,58,237,0.25)',
      borderRadius: '20px', overflow: 'hidden',
      boxShadow: '0 0 40px rgba(124,58,237,0.1)',
      position: 'relative',
    }}>
      {/* Gradient top line */}
      <div style={{ height: '2px', background: 'linear-gradient(90deg, #7c3aed, #4f46e5, #10b981)' }} />

      <div style={{ padding: '24px' }}>
        {/* Header row */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '20px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
            <div style={{ width: '32px', height: '32px', background: 'rgba(124,58,237,0.15)', border: '1px solid rgba(124,58,237,0.3)', borderRadius: '8px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <Icons.Fire width={16} height={16} style={{ color: '#a78bfa' }} />
            </div>
            <div>
              <p style={{ fontSize: '14px', fontWeight: '700', color: '#f1f5f9' }}>Token Usage — This Run</p>
              <p style={{ fontSize: '11px', color: '#475569', marginTop: '1px' }}>Session {sessionId?.slice(0, 8)}...</p>
            </div>
          </div>
          <div style={{
            display: 'flex', alignItems: 'center', gap: '6px',
            background: 'rgba(16,185,129,0.1)', border: '1px solid rgba(16,185,129,0.25)',
            borderRadius: '20px', padding: '5px 12px',
          }}>
            <Icons.TrendUp width={12} height={12} style={{ color: '#10b981' }} />
            <span style={{ fontSize: '12px', fontWeight: '700', color: '#10b981' }}>{pct.toFixed(1)}% saved</span>
          </div>
        </div>

        {/* Token metrics */}
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '12px', marginBottom: '20px' }}>
          {[
            { label: 'Total Tokens', value: summary.total_tokens?.toLocaleString() || '0' },
            { label: 'Input', value: summary.total_input_tokens?.toLocaleString() || '0', sub: 'prompt' },
            { label: 'Output', value: summary.total_output_tokens?.toLocaleString() || '0', sub: 'completion' },
            { label: 'LLM Calls', value: summary.call_count || 0 },
          ].map((m, i) => (
            <div key={i} style={{ background: 'rgba(255,255,255,0.03)', borderRadius: '12px', padding: '14px', textAlign: 'center', border: '1px solid rgba(255,255,255,0.05)' }}>
              <p style={{ fontSize: '20px', fontWeight: '800', color: '#f1f5f9', fontFamily: 'monospace', letterSpacing: '-0.5px', lineHeight: 1 }}>{m.value}</p>
              <p style={{ fontSize: '11px', color: '#475569', marginTop: '5px' }}>{m.label}</p>
              {m.sub && <p style={{ fontSize: '10px', color: '#334155' }}>{m.sub}</p>}
            </div>
          ))}
        </div>

        {/* Cost comparison */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '12px', marginBottom: '20px' }}>
          <CostBox label="Actual cost" value={`$${summary.total_cost_usd?.toFixed(6)}`} color="#f1f5f9" />
          <CostBox label="GPT-4 Turbo baseline" value={`$${summary.baseline_cost_usd?.toFixed(6)}`} color="#475569" dim />
          <CostBox label="You saved" value={`$${summary.total_saved_usd?.toFixed(6)}`} color="#10b981" green />
        </div>

        {/* Savings bar */}
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', color: '#475569', marginBottom: '8px' }}>
            <span>Savings vs GPT-4 Turbo baseline</span>
            <span style={{ color, fontWeight: '700' }}>{pct.toFixed(1)}%</span>
          </div>
          <div style={{ height: '6px', background: 'rgba(255,255,255,0.05)', borderRadius: '6px', overflow: 'hidden' }}>
            <div style={{
              height: '100%', borderRadius: '6px',
              background: `linear-gradient(90deg, ${color}cc, ${color})`,
              width: `${Math.min(pct, 100)}%`,
              transition: 'width 1.2s cubic-bezier(0.34, 1.56, 0.64, 1)',
              boxShadow: `0 0 10px ${color}60`,
            }} />
          </div>
        </div>

        {/* Models used */}
        {summary.models_used?.length > 0 && (
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '6px', marginTop: '16px' }}>
            {summary.models_used.map((m) => (
              <span key={m} style={{
                fontSize: '11px', color: '#a78bfa', fontFamily: 'monospace',
                background: 'rgba(124,58,237,0.1)', border: '1px solid rgba(124,58,237,0.2)',
                padding: '3px 10px', borderRadius: '20px',
              }}>{m}</span>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

function CostBox({ label, value, color, dim, green }) {
  return (
    <div style={{
      borderRadius: '12px', padding: '14px', textAlign: 'center',
      background: green ? 'rgba(16,185,129,0.07)' : 'rgba(255,255,255,0.02)',
      border: `1px solid ${green ? 'rgba(16,185,129,0.2)' : 'rgba(255,255,255,0.05)'}`,
    }}>
      <p style={{ fontSize: '11px', color: green ? '#047857' : '#334155', marginBottom: '6px' }}>{label}</p>
      <p style={{ fontSize: '16px', fontWeight: '700', color, fontFamily: 'monospace', letterSpacing: '-0.5px', opacity: dim ? 0.6 : 1 }}>{value}</p>
    </div>
  );
}
