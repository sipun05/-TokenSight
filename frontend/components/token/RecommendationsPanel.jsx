'use client';

import { useState, useEffect } from 'react';
import { getRecommendations } from '../../lib/api';
import { Icons } from '../ui/Icons';

const QUALITY_COLOR = { exceptional: '#a78bfa', excellent: '#818cf8', 'very good': '#34d399', good: '#38bdf8', moderate: '#fbbf24' };

export default function RecommendationsPanel({ sessionId }) {
  const [recs,    setRecs]    = useState([]);
  const [ctx,     setCtx]     = useState(null);
  const [loading, setLoading] = useState(true);
  const [scope,   setScope]   = useState('global');

  useEffect(() => {
    const load = async () => {
      setLoading(true);
      try {
        const sid = scope === 'session' ? sessionId : undefined;
        const r = await getRecommendations(sid);
        setRecs(r.data.recommendations || []);
        setCtx(r.data.context || null);
      } catch { }
      finally { setLoading(false); }
    };
    load();
  }, [sessionId, scope]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '28px', maxWidth: '860px' }}>
      {/* Header */}
      <div className="animate-slide-up" style={{ opacity: 0 }}>
        <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', gap: '16px' }}>
          <div>
            <h1 style={{ fontSize: '26px', fontWeight: '800', color: '#f1f5f9', letterSpacing: '-0.5px' }}>Savings Recommendations</h1>
            <p style={{ fontSize: '14px', color: '#475569', marginTop: '6px' }}>
              Based on your actual usage patterns — here's how to cut costs without sacrificing quality.
            </p>
          </div>
          {sessionId && (
            <div style={{ display: 'flex', background: 'rgba(255,255,255,0.03)', border: '1px solid rgba(255,255,255,0.08)', borderRadius: '10px', overflow: 'hidden', flexShrink: 0 }}>
              {['global', 'session'].map(s => (
                <button key={s} onClick={() => setScope(s)}
                  style={{
                    padding: '8px 16px', border: 'none', fontFamily: 'inherit',
                    fontSize: '12px', fontWeight: '600', textTransform: 'capitalize',
                    cursor: 'pointer', transition: 'all 0.2s',
                    background: scope === s ? '#7c3aed' : 'transparent',
                    color: scope === s ? '#fff' : '#475569',
                  }}>{s}</button>
              ))}
            </div>
          )}
        </div>
      </div>

      {/* Savings banner */}
      {ctx && (
        <div className="animate-slide-up delay-100" style={{ opacity: 0 }}>
          <div style={{
            background: 'linear-gradient(135deg, rgba(16,185,129,0.07) 0%, rgba(5,7,15,0) 70%)',
            border: '1px solid rgba(16,185,129,0.2)', borderRadius: '20px', padding: '24px',
            position: 'relative', overflow: 'hidden',
          }}>
            <div style={{ height: '1px', background: 'linear-gradient(90deg, transparent, rgba(16,185,129,0.4), transparent)', position: 'absolute', top: 0, left: 0, right: 0 }} />
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '20px' }}>
              <div>
                <p style={{ fontSize: '11px', fontWeight: '700', color: '#047857', textTransform: 'uppercase', letterSpacing: '0.1em', marginBottom: '8px' }}>
                  Savings vs {ctx.baseline_model}
                </p>
                <p style={{ fontSize: '40px', fontWeight: '900', color: '#10b981', letterSpacing: '-2px', lineHeight: 1, fontFamily: 'monospace' }}>
                  ${ctx.total_saved_vs_baseline_usd?.toFixed(4)}
                </p>
                <p style={{ fontSize: '13px', color: '#047857', marginTop: '8px' }}>{ctx.message}</p>
              </div>
              <div style={{ display: 'flex', gap: '32px' }}>
                <div>
                  <p style={{ fontSize: '11px', color: '#334155' }}>Actual spend</p>
                  <p style={{ fontSize: '24px', fontWeight: '800', color: '#f1f5f9', fontFamily: 'monospace', letterSpacing: '-0.5px' }}>
                    ${ctx.total_actual_cost_usd?.toFixed(4)}
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Recs list */}
      {loading ? (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          {[...Array(3)].map((_, i) => (
            <div key={i} className="shimmer" style={{ height: '96px', borderRadius: '16px' }} />
          ))}
        </div>
      ) : recs.length === 0 ? (
        <div style={{
          background: 'rgba(255,255,255,0.02)', border: '1px solid rgba(255,255,255,0.07)',
          borderRadius: '20px', padding: '60px 40px', textAlign: 'center',
        }}>
          <div style={{ width: '52px', height: '52px', background: 'rgba(255,255,255,0.03)', border: '1px solid rgba(255,255,255,0.07)', borderRadius: '14px', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 16px' }}>
            <Icons.Sparkles width={22} height={22} style={{ color: '#334155' }} />
          </div>
          <p style={{ fontSize: '16px', fontWeight: '600', color: '#475569', marginBottom: '6px' }}>No recommendations yet</p>
          <p style={{ fontSize: '13px', color: '#334155' }}>Run an analysis to get personalized model recommendations.</p>
        </div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          {recs.map((rec, i) => (
            <RecCard key={i} rec={rec} rank={i + 1} delay={`${i * 0.06}s`} />
          ))}
        </div>
      )}
    </div>
  );
}

function RecCard({ rec, rank, delay }) {
  const [open, setOpen] = useState(false);
  const alt = rec.top_alternative;
  const savingsPct = rec.projected_savings_pct;
  const color = savingsPct >= 80 ? '#10b981' : savingsPct >= 50 ? '#f59e0b' : '#7c3aed';

  return (
    <div className="animate-slide-up" style={{ animationDelay: delay, opacity: 0 }}>
      <div style={{
        background: 'rgba(255,255,255,0.025)', border: '1px solid rgba(255,255,255,0.07)',
        borderRadius: '16px', overflow: 'hidden', boxShadow: '0 4px 24px rgba(0,0,0,0.3)',
        transition: 'border-color 0.2s',
      }}>
        <div style={{ padding: '20px 22px' }}>
          <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', gap: '16px' }}>
            <div style={{ display: 'flex', gap: '14px', flex: 1, minWidth: 0 }}>
              {/* Rank */}
              <div style={{
                width: '36px', height: '36px', borderRadius: '10px', flexShrink: 0,
                background: 'rgba(124,58,237,0.1)', border: '1px solid rgba(124,58,237,0.25)',
                display: 'flex', alignItems: 'center', justifyContent: 'center',
                fontSize: '14px', fontWeight: '800', color: '#a78bfa',
              }}>#{rank}</div>

              <div style={{ flex: 1, minWidth: 0 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px', flexWrap: 'wrap' }}>
                  <span style={{ fontSize: '11px', fontWeight: '600', color: '#475569', background: 'rgba(255,255,255,0.04)', border: '1px solid rgba(255,255,255,0.07)', borderRadius: '6px', padding: '3px 8px', textTransform: 'capitalize' }}>
                    {rec.task_type?.replace(/_/g, ' ')}
                  </span>
                  <span style={{ fontSize: '11px', color: '#334155' }}>{rec.calls} calls · {rec.tokens_used?.toLocaleString()} tokens used</span>
                </div>

                {/* Model switch */}
                <div style={{ display: 'flex', alignItems: 'center', gap: '10px', flexWrap: 'wrap' }}>
                  <span style={{ fontSize: '14px', fontWeight: '600', color: '#a78bfa', background: 'rgba(124,58,237,0.08)', border: '1px solid rgba(124,58,237,0.2)', borderRadius: '8px', padding: '5px 12px' }}>
                    {rec.current_model_name}
                  </span>
                  <Icons.ArrowRight width={16} height={16} style={{ color: '#334155', flexShrink: 0 }} />
                  <span style={{ fontSize: '14px', fontWeight: '600', color: '#34d399', background: 'rgba(16,185,129,0.08)', border: '1px solid rgba(16,185,129,0.2)', borderRadius: '8px', padding: '5px 12px' }}>
                    {alt?.display_name}
                  </span>
                </div>

                {alt?.description && (
                  <p style={{ fontSize: '12px', color: '#334155', marginTop: '8px', lineHeight: 1.5 }}>{alt.description}</p>
                )}
              </div>
            </div>

            {/* Savings badge */}
            <div style={{
              background: `linear-gradient(135deg, ${color}15, ${color}08)`,
              border: `1px solid ${color}30`,
              borderRadius: '14px', padding: '14px 18px', textAlign: 'center', flexShrink: 0,
            }}>
              <p style={{ fontSize: '28px', fontWeight: '900', color, fontFamily: 'monospace', lineHeight: 1, letterSpacing: '-1px' }}>
                -{savingsPct}%
              </p>
              <p style={{ fontSize: '10px', color: `${color}aa`, fontWeight: '600', marginTop: '4px' }}>cost</p>
              <p style={{ fontSize: '11px', color: '#334155', fontFamily: 'monospace', marginTop: '6px' }}>
                ${rec.projected_savings_usd?.toFixed(6)}
              </p>
            </div>
          </div>

          {/* Expand toggle */}
          {rec.all_alternatives?.length > 1 && (
            <button onClick={() => setOpen(!open)}
              style={{
                display: 'flex', alignItems: 'center', gap: '6px', marginTop: '14px',
                fontSize: '12px', fontWeight: '600', color: '#475569',
                background: 'none', border: 'none', cursor: 'pointer', fontFamily: 'inherit',
                transition: 'color 0.2s',
              }}
              onMouseEnter={e => e.currentTarget.style.color = '#a78bfa'}
              onMouseLeave={e => e.currentTarget.style.color = '#475569'}
            >
              {open ? <Icons.ChevronUp width={14} height={14} /> : <Icons.ChevronDown width={14} height={14} />}
              {open ? 'Hide' : 'Show'} all {rec.all_alternatives.length} alternatives
            </button>
          )}
        </div>

        {/* Expanded alternatives */}
        {open && rec.all_alternatives && (
          <div style={{ borderTop: '1px solid rgba(255,255,255,0.06)', background: 'rgba(255,255,255,0.015)' }}>
            {rec.all_alternatives.map((a, j) => (
              <div key={j} style={{
                display: 'flex', alignItems: 'center', justifyContent: 'space-between',
                padding: '12px 22px', borderBottom: '1px solid rgba(255,255,255,0.04)',
              }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                  <div style={{ width: '8px', height: '8px', borderRadius: '2px', background: QUALITY_COLOR[a.quality] || '#475569' }} />
                  <div>
                    <p style={{ fontSize: '13px', fontWeight: '600', color: '#e2e8f0' }}>{a.display_name}</p>
                    <p style={{ fontSize: '11px', color: '#334155', marginTop: '1px' }}>{a.provider} · {a.speed} · {a.quality}</p>
                  </div>
                </div>
                <div style={{ textAlign: 'right', display: 'flex', gap: '20px', alignItems: 'center' }}>
                  <div>
                    <p style={{ fontSize: '11px', color: '#334155', fontFamily: 'monospace' }}>${a.input_cost_per_1m}/1M in</p>
                    <p style={{ fontSize: '11px', color: '#334155', fontFamily: 'monospace' }}>${a.output_cost_per_1m}/1M out</p>
                  </div>
                  <p style={{ fontSize: '16px', fontWeight: '800', color: '#10b981', fontFamily: 'monospace' }}>-{a.savings_percentage}%</p>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
