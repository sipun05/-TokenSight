'use client';

import { useState, useEffect } from 'react';
import { compareModels, listModels } from '../../lib/api';
import { Icons } from '../ui/Icons';

const TIER_STYLE = {
  flagship:             { color: '#a78bfa', bg: 'rgba(124,58,237,0.1)',  border: 'rgba(124,58,237,0.25)' },
  premium:              { color: '#fbbf24', bg: 'rgba(245,158,11,0.1)',  border: 'rgba(245,158,11,0.25)' },
  efficient:            { color: '#34d399', bg: 'rgba(16,185,129,0.1)',  border: 'rgba(16,185,129,0.25)' },
  budget:               { color: '#38bdf8', bg: 'rgba(14,165,233,0.1)',  border: 'rgba(14,165,233,0.25)' },
  reasoning:            { color: '#f472b6', bg: 'rgba(244,63,94,0.1)',   border: 'rgba(244,63,94,0.25)'  },
  'reasoning-efficient':{ color: '#fb923c', bg: 'rgba(249,115,22,0.1)', border: 'rgba(249,115,22,0.25)' },
};

const PROVIDER_COLOR = { openai: '#10b981', anthropic: '#f59e0b', google: '#0ea5e9', meta: '#7c3aed' };

function TierBadge({ tier }) {
  const s = TIER_STYLE[tier] || { color: '#64748b', bg: 'rgba(255,255,255,0.05)', border: 'rgba(255,255,255,0.1)' };
  return (
    <span style={{
      fontSize: '10px', fontWeight: '700', letterSpacing: '0.06em',
      color: s.color, background: s.bg, border: `1px solid ${s.border}`,
      borderRadius: '20px', padding: '3px 8px', textTransform: 'uppercase',
    }}>{tier}</span>
  );
}

function TokenSlider({ label, value, onChange, min = 100, max = 50000 }) {
  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: '10px' }}>
        <label style={{ fontSize: '12px', fontWeight: '600', color: '#64748b', textTransform: 'uppercase', letterSpacing: '0.08em' }}>
          {label}
        </label>
        <div style={{ display: 'flex', alignItems: 'baseline', gap: '6px' }}>
          <span style={{ fontSize: '20px', fontWeight: '800', color: '#f1f5f9', fontFamily: 'monospace', letterSpacing: '-0.5px' }}>
            {value.toLocaleString()}
          </span>
          <span style={{ fontSize: '11px', color: '#334155' }}>~{Math.round(value * 0.75)} words</span>
        </div>
      </div>
      <input type="range" min={min} max={max} step={100} value={value}
        onChange={(e) => onChange(parseInt(e.target.value))}
        style={{ width: '100%', accentColor: '#7c3aed', cursor: 'pointer' }}
      />
      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '10px', color: '#1e2535', marginTop: '4px' }}>
        <span>{min.toLocaleString()}</span><span>{max.toLocaleString()}</span>
      </div>
    </div>
  );
}

export default function ModelComparison() {
  const [inputTokens,  setInput]   = useState(1000);
  const [outputTokens, setOutput]  = useState(500);
  const [results,      setResults] = useState([]);
  const [allModels,    setAll]     = useState([]);
  const [loading,      setLoading] = useState(false);
  const [insight,      setInsight] = useState('');

  useEffect(() => {
    listModels().then(r => setAll(r.data.models || [])).catch(() => {});
  }, []);

  const handleCompare = async () => {
    setLoading(true);
    try {
      const r = await compareModels(inputTokens, outputTokens);
      setResults(r.data.comparison || []);
      setInsight(r.data.insight || '');
    } catch { }
    finally { setLoading(false); }
  };

  const cheapest    = results[0];
  const mostExp     = results[results.length - 1];
  const totalTokens = inputTokens + outputTokens;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '28px', maxWidth: '1100px' }}>
      {/* Header */}
      <div className="animate-slide-up" style={{ opacity: 0 }}>
        <h1 style={{ fontSize: '26px', fontWeight: '800', color: '#f1f5f9', letterSpacing: '-0.5px' }}>Model Comparison</h1>
        <p style={{ fontSize: '14px', color: '#475569', marginTop: '6px' }}>
          Enter your expected token counts to see exactly what each model costs.
        </p>
      </div>

      {/* Controls */}
      <div className="animate-slide-up delay-100" style={{ opacity: 0 }}>
        <div style={{ background: 'rgba(255,255,255,0.025)', border: '1px solid rgba(255,255,255,0.07)', borderRadius: '20px', padding: '28px', boxShadow: '0 4px 24px rgba(0,0,0,0.3)' }}>
          <div style={{ height: '1px', background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.06), transparent)', marginBottom: '24px', marginTop: '-4px', marginLeft: '-28px', marginRight: '-28px' }} />
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '32px', marginBottom: '24px' }}>
            <TokenSlider label="Input Tokens (prompt)" value={inputTokens}  onChange={setInput}  />
            <TokenSlider label="Output Tokens (response)" value={outputTokens} onChange={setOutput} />
          </div>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <div style={{ display: 'flex', gap: '20px' }}>
              <Stat label="Total tokens" value={totalTokens.toLocaleString()} />
              <Stat label="Input/Output ratio" value={`${Math.round((inputTokens/totalTokens)*100)}% / ${Math.round((outputTokens/totalTokens)*100)}%`} />
            </div>
            <button onClick={handleCompare} disabled={loading}
              style={{
                display: 'flex', alignItems: 'center', gap: '8px',
                padding: '10px 24px', borderRadius: '12px', border: 'none',
                fontFamily: 'inherit', fontWeight: '600', fontSize: '14px',
                cursor: loading ? 'not-allowed' : 'pointer',
                background: loading ? 'rgba(255,255,255,0.05)' : 'linear-gradient(135deg, #7c3aed, #4f46e5)',
                color: loading ? '#334155' : '#fff',
                boxShadow: loading ? 'none' : '0 0 20px rgba(124,58,237,0.35)',
              }}>
              {loading
                ? <><Icons.Loader width={16} height={16} className="animate-spin" /> Comparing…</>
                : <><Icons.Scale width={16} height={16} /> Compare All Models</>
              }
            </button>
          </div>
        </div>
      </div>

      {/* Insight banner */}
      {insight && (
        <div style={{ display: 'flex', alignItems: 'flex-start', gap: '12px', background: 'rgba(79,70,229,0.07)', border: '1px solid rgba(79,70,229,0.2)', borderRadius: '14px', padding: '16px 20px' }}>
          <Icons.Sparkles width={16} height={16} style={{ color: '#818cf8', flexShrink: 0, marginTop: '1px' }} />
          <p style={{ fontSize: '13px', color: '#818cf8', lineHeight: 1.5 }}>{insight}</p>
        </div>
      )}

      {/* Comparison table */}
      {results.length > 0 && (
        <div className="animate-slide-up" style={{ opacity: 0 }}>
          {/* Winner bar */}
          {cheapest && mostExp && (
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginBottom: '16px' }}>
              <div style={{ background: 'rgba(16,185,129,0.06)', border: '1px solid rgba(16,185,129,0.2)', borderRadius: '14px', padding: '16px 20px', display: 'flex', alignItems: 'center', gap: '12px' }}>
                <div style={{ width: '32px', height: '32px', background: 'rgba(16,185,129,0.15)', borderRadius: '8px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                  <Icons.TrendUp width={16} height={16} style={{ color: '#10b981' }} />
                </div>
                <div>
                  <p style={{ fontSize: '11px', color: '#047857', fontWeight: '600' }}>CHEAPEST OPTION</p>
                  <p style={{ fontSize: '16px', fontWeight: '700', color: '#34d399' }}>{cheapest.display_name}</p>
                  <p style={{ fontSize: '12px', color: '#10b981', fontFamily: 'monospace' }}>${cheapest.cost_usd?.toFixed(8)}</p>
                </div>
              </div>
              <div style={{ background: 'rgba(255,255,255,0.02)', border: '1px solid rgba(255,255,255,0.07)', borderRadius: '14px', padding: '16px 20px', display: 'flex', alignItems: 'center', gap: '12px' }}>
                <div style={{ width: '32px', height: '32px', background: 'rgba(244,63,94,0.1)', borderRadius: '8px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                  <Icons.Fire width={16} height={16} style={{ color: '#f43f5e' }} />
                </div>
                <div>
                  <p style={{ fontSize: '11px', color: '#475569', fontWeight: '600' }}>MOST EXPENSIVE</p>
                  <p style={{ fontSize: '16px', fontWeight: '700', color: '#f1f5f9' }}>{mostExp.display_name}</p>
                  <p style={{ fontSize: '12px', color: '#64748b', fontFamily: 'monospace' }}>${mostExp.cost_usd?.toFixed(8)}</p>
                </div>
              </div>
            </div>
          )}

          {/* Table */}
          <div style={{ background: 'rgba(255,255,255,0.025)', border: '1px solid rgba(255,255,255,0.07)', borderRadius: '20px', overflow: 'hidden', boxShadow: '0 4px 24px rgba(0,0,0,0.3)' }}>
            <div style={{ overflowX: 'auto' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                <thead>
                  <tr style={{ borderBottom: '1px solid rgba(255,255,255,0.06)' }}>
                    {['Model', 'Provider', 'Tier', 'Cost (this call)', '$/1M input', '$/1M output', 'Saves vs priciest', 'Quality', 'Speed'].map(h => (
                      <th key={h} style={{ padding: '14px 16px', fontSize: '10px', fontWeight: '700', color: '#334155', textTransform: 'uppercase', letterSpacing: '0.07em', textAlign: h.includes('$') || h.includes('Cost') || h.includes('Saves') ? 'right' : 'left', whiteSpace: 'nowrap' }}>{h}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {results.map((m, i) => {
                    const isBest = i === 0;
                    return (
                      <tr key={m.model_id} style={{ borderBottom: '1px solid rgba(255,255,255,0.04)', background: isBest ? 'rgba(16,185,129,0.04)' : 'transparent', transition: 'background 0.15s' }}
                        onMouseEnter={e => !isBest && (e.currentTarget.style.background = 'rgba(255,255,255,0.02)')}
                        onMouseLeave={e => !isBest && (e.currentTarget.style.background = 'transparent')}
                      >
                        <td style={{ padding: '14px 16px', whiteSpace: 'nowrap' }}>
                          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                            <span style={{ fontSize: '13px', fontWeight: '600', color: '#e2e8f0' }}>{m.display_name}</span>
                            {isBest && <span style={{ fontSize: '10px', fontWeight: '700', color: '#10b981', background: 'rgba(16,185,129,0.1)', border: '1px solid rgba(16,185,129,0.25)', padding: '2px 7px', borderRadius: '20px' }}>BEST</span>}
                          </div>
                        </td>
                        <td style={{ padding: '14px 16px' }}>
                          <span style={{ fontSize: '12px', fontWeight: '600', color: PROVIDER_COLOR[m.provider] || '#64748b', textTransform: 'capitalize' }}>{m.provider}</span>
                        </td>
                        <td style={{ padding: '14px 16px' }}><TierBadge tier={m.tier} /></td>
                        <td style={{ padding: '14px 16px', textAlign: 'right', fontFamily: 'monospace', fontSize: '13px', color: isBest ? '#34d399' : '#f1f5f9', fontWeight: '600' }}>
                          ${m.cost_usd?.toFixed(8)}
                        </td>
                        <td style={{ padding: '14px 16px', textAlign: 'right', fontFamily: 'monospace', fontSize: '12px', color: '#475569' }}>${m.input_cost_per_1m}</td>
                        <td style={{ padding: '14px 16px', textAlign: 'right', fontFamily: 'monospace', fontSize: '12px', color: '#475569' }}>${m.output_cost_per_1m}</td>
                        <td style={{ padding: '14px 16px', textAlign: 'right' }}>
                          {m.savings_vs_most_expensive_pct > 0
                            ? <span style={{ fontSize: '13px', fontWeight: '700', color: '#10b981' }}>-{m.savings_vs_most_expensive_pct?.toFixed(1)}%</span>
                            : <span style={{ fontSize: '13px', color: '#1e2535' }}>—</span>
                          }
                        </td>
                        <td style={{ padding: '14px 16px', fontSize: '12px', color: '#64748b', textTransform: 'capitalize' }}>{m.quality}</td>
                        <td style={{ padding: '14px 16px', fontSize: '12px', color: '#64748b', textTransform: 'capitalize' }}>{m.speed}</td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* Model cards (when no comparison yet) */}
      {allModels.length > 0 && results.length === 0 && (
        <div className="animate-slide-up delay-200" style={{ opacity: 0 }}>
          <p style={{ fontSize: '15px', fontWeight: '600', color: '#e2e8f0', marginBottom: '16px' }}>All Tracked Models</p>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '12px' }}>
            {allModels.map((m) => (
              <ModelCard key={m.model_id} model={m} />
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function ModelCard({ model: m }) {
  const ps = PROVIDER_COLOR[m.provider] || '#64748b';
  const ts = TIER_STYLE[m.tier] || {};
  return (
    <div style={{
      background: 'rgba(255,255,255,0.02)', border: '1px solid rgba(255,255,255,0.07)',
      borderRadius: '16px', padding: '18px', cursor: 'default',
      transition: 'all 0.2s',
    }}
      onMouseEnter={e => { e.currentTarget.style.background = 'rgba(255,255,255,0.04)'; e.currentTarget.style.borderColor = 'rgba(255,255,255,0.12)'; }}
      onMouseLeave={e => { e.currentTarget.style.background = 'rgba(255,255,255,0.02)'; e.currentTarget.style.borderColor = 'rgba(255,255,255,0.07)'; }}
    >
      <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', gap: '8px', marginBottom: '10px' }}>
        <p style={{ fontSize: '14px', fontWeight: '700', color: '#e2e8f0' }}>{m.display_name}</p>
        <TierBadge tier={m.tier} />
      </div>
      <p style={{ fontSize: '12px', color: '#334155', lineHeight: 1.5, marginBottom: '12px' }}>{m.description}</p>
      <div style={{ display: 'flex', gap: '8px', marginBottom: '10px' }}>
        <span style={{ fontSize: '11px', color: '#10b981', background: 'rgba(16,185,129,0.08)', padding: '3px 8px', borderRadius: '6px' }}>{m.speed}</span>
        <span style={{ fontSize: '11px', color: '#0ea5e9', background: 'rgba(14,165,233,0.08)', padding: '3px 8px', borderRadius: '6px' }}>{m.quality}</span>
      </div>
      <div style={{ display: 'flex', justifyContent: 'space-between', paddingTop: '10px', borderTop: '1px solid rgba(255,255,255,0.05)' }}>
        <div><p style={{ fontSize: '10px', color: '#334155' }}>Input</p><p style={{ fontSize: '13px', fontWeight: '700', color: '#f1f5f9', fontFamily: 'monospace' }}>${m.input_cost_per_1m}<span style={{ fontSize: '10px', color: '#334155' }}>/1M</span></p></div>
        <div style={{ textAlign: 'right' }}><p style={{ fontSize: '10px', color: '#334155' }}>Output</p><p style={{ fontSize: '13px', fontWeight: '700', color: '#f1f5f9', fontFamily: 'monospace' }}>${m.output_cost_per_1m}<span style={{ fontSize: '10px', color: '#334155' }}>/1M</span></p></div>
      </div>
    </div>
  );
}

function Stat({ label, value }) {
  return (
    <div>
      <p style={{ fontSize: '11px', color: '#334155', marginBottom: '2px' }}>{label}</p>
      <p style={{ fontSize: '15px', fontWeight: '700', color: '#f1f5f9', fontFamily: 'monospace' }}>{value}</p>
    </div>
  );
}
