'use client';

import { useEffect, useState, useCallback, useRef } from 'react';
import {
  AreaChart, Area, BarChart, Bar, PieChart, Pie, Cell,
  XAxis, YAxis, Tooltip, ResponsiveContainer,
} from 'recharts';
import { getSavingsSummary, getTokenOverview } from '../../lib/api';
import { Icons } from '../ui/Icons';

const PALETTE = ['#7c3aed', '#6366f1', '#0ea5e9', '#10b981', '#f59e0b', '#f43f5e', '#ec4899'];

/* ─── Animated number ─────────────────────────────────────────────────────── */
function AnimatedNum({ value, prefix = '', suffix = '', decimals = 0, className = '' }) {
  const [display, setDisplay] = useState(0);
  const prev = useRef(0);
  useEffect(() => {
    const target = parseFloat(value) || 0;
    const start = prev.current;
    const delta = target - start;
    const dur = 800;
    const startTime = performance.now();
    const tick = (now) => {
      const t = Math.min((now - startTime) / dur, 1);
      const ease = 1 - Math.pow(1 - t, 3);
      setDisplay(start + delta * ease);
      if (t < 1) requestAnimationFrame(tick);
      else { prev.current = target; }
    };
    requestAnimationFrame(tick);
  }, [value]);
  const fmt = typeof display === 'number'
    ? decimals > 0 ? display.toFixed(decimals) : Math.round(display).toLocaleString()
    : display;
  return <span className={className}>{prefix}{fmt}{suffix}</span>;
}

/* ─── Stat card ───────────────────────────────────────────────────────────── */
function StatCard({ label, value, sub, prefix = '', suffix = '', decimals = 0, accent, icon: Icon, glow, delay = '0s' }) {
  return (
    <div className="animate-slide-up" style={{ animationDelay: delay, opacity: 0 }}>
      <div style={{
        background: glow
          ? 'linear-gradient(135deg, rgba(16,185,129,0.08) 0%, rgba(5,7,15,0) 60%)'
          : 'rgba(255,255,255,0.025)',
        border: `1px solid ${glow ? 'rgba(16,185,129,0.2)' : 'rgba(255,255,255,0.07)'}`,
        borderRadius: '16px',
        padding: '24px',
        position: 'relative',
        overflow: 'hidden',
        boxShadow: glow ? '0 0 30px rgba(16,185,129,0.08)' : '0 4px 24px rgba(0,0,0,0.3)',
      }}>
        {/* Shine */}
        <div style={{
          position: 'absolute', top: 0, left: 0, right: 0, height: '1px',
          background: glow
            ? 'linear-gradient(90deg, transparent, rgba(16,185,129,0.4), transparent)'
            : 'linear-gradient(90deg, transparent, rgba(255,255,255,0.08), transparent)',
        }} />
        <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', gap: '12px' }}>
          <div style={{ flex: 1 }}>
            <p style={{ fontSize: '11px', fontWeight: '600', color: '#475569', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '10px' }}>
              {label}
            </p>
            <p style={{
              fontSize: '28px', fontWeight: '800', lineHeight: 1,
              fontFamily: 'var(--font-mono, monospace)',
              color: accent ? '#34d399' : '#f1f5f9',
              letterSpacing: '-1px',
            }}>
              <AnimatedNum value={value} prefix={prefix} suffix={suffix} decimals={decimals} />
            </p>
            {sub && <p style={{ fontSize: '12px', color: '#334155', marginTop: '6px' }}>{sub}</p>}
          </div>
          {Icon && (
            <div style={{
              width: '40px', height: '40px', borderRadius: '10px', flexShrink: 0,
              background: glow ? 'rgba(16,185,129,0.12)' : 'rgba(124,58,237,0.1)',
              border: `1px solid ${glow ? 'rgba(16,185,129,0.2)' : 'rgba(124,58,237,0.2)'}`,
              display: 'flex', alignItems: 'center', justifyContent: 'center',
            }}>
              <Icon width={18} height={18} style={{ color: glow ? '#10b981' : '#7c3aed' }} />
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

/* ─── Savings ring ────────────────────────────────────────────────────────── */
function SavingsRing({ percentage }) {
  const r = 54, circ = 2 * Math.PI * r;
  const [pct, setPct] = useState(0);
  useEffect(() => {
    const t = setTimeout(() => setPct(percentage), 300);
    return () => clearTimeout(t);
  }, [percentage]);
  const dash = (pct / 100) * circ;
  const color = pct >= 70 ? '#10b981' : pct >= 40 ? '#f59e0b' : '#7c3aed';

  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: '16px' }}>
      <div style={{ position: 'relative', width: 144, height: 144 }}>
        {/* Outer glow ring */}
        <div style={{
          position: 'absolute', inset: '-6px', borderRadius: '50%',
          background: `radial-gradient(circle, ${color}15 0%, transparent 70%)`,
        }} />
        <svg width={144} height={144} viewBox="0 0 144 144" style={{ transform: 'rotate(-90deg)' }}>
          {/* Track */}
          <circle cx="72" cy="72" r={r} fill="none" stroke="rgba(255,255,255,0.05)" strokeWidth="10" />
          {/* Background arc */}
          <circle cx="72" cy="72" r={r} fill="none" stroke="rgba(255,255,255,0.03)" strokeWidth="10"
            strokeDasharray={`${circ * 0.25} ${circ * 0.75}`} />
          {/* Progress */}
          <circle cx="72" cy="72" r={r} fill="none" stroke={color} strokeWidth="10"
            strokeDasharray={`${dash} ${circ}`} strokeLinecap="round"
            style={{ transition: 'stroke-dasharray 1.2s cubic-bezier(0.34, 1.56, 0.64, 1)', filter: `drop-shadow(0 0 6px ${color}80)` }}
          />
        </svg>
        <div style={{
          position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column',
          alignItems: 'center', justifyContent: 'center',
        }}>
          <span style={{ fontSize: '28px', fontWeight: '800', color: '#f1f5f9', letterSpacing: '-1px', fontFamily: 'var(--font-mono, monospace)', lineHeight: 1 }}>
            {pct.toFixed(1)}%
          </span>
          <span style={{ fontSize: '11px', color: '#475569', marginTop: '4px', fontWeight: '500' }}>saved</span>
        </div>
      </div>
    </div>
  );
}

/* ─── Custom Tooltip ──────────────────────────────────────────────────────── */
function ChartTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null;
  return (
    <div style={{
      background: '#0d1117', border: '1px solid rgba(255,255,255,0.1)',
      borderRadius: '12px', padding: '12px 16px',
      boxShadow: '0 20px 40px rgba(0,0,0,0.5)',
    }}>
      <p style={{ color: '#64748b', fontSize: '11px', marginBottom: '8px' }}>{label}</p>
      {payload.map((p, i) => (
        <div key={i} style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '4px' }}>
          <div style={{ width: '8px', height: '8px', borderRadius: '2px', background: p.color }} />
          <span style={{ color: '#94a3b8', fontSize: '12px' }}>{p.name}:</span>
          <span style={{ color: '#f1f5f9', fontSize: '12px', fontWeight: '600', fontFamily: 'monospace' }}>
            {typeof p.value === 'number' ? p.value.toLocaleString() : p.value}
          </span>
        </div>
      ))}
    </div>
  );
}

/* ─── Section header ──────────────────────────────────────────────────────── */
function SectionHeader({ title, sub }) {
  return (
    <div style={{ marginBottom: '20px' }}>
      <h2 style={{ fontSize: '15px', fontWeight: '600', color: '#e2e8f0', letterSpacing: '-0.2px' }}>{title}</h2>
      {sub && <p style={{ fontSize: '12px', color: '#334155', marginTop: '3px' }}>{sub}</p>}
    </div>
  );
}

/* ─── Glass panel ─────────────────────────────────────────────────────────── */
function Panel({ children, style = {} }) {
  return (
    <div style={{
      background: 'rgba(255,255,255,0.025)',
      border: '1px solid rgba(255,255,255,0.07)',
      borderRadius: '20px',
      padding: '24px',
      position: 'relative', overflow: 'hidden',
      boxShadow: '0 4px 24px rgba(0,0,0,0.3)',
      ...style,
    }}>
      {/* Top shine line */}
      <div style={{
        position: 'absolute', top: 0, left: 0, right: 0, height: '1px',
        background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.06), transparent)',
      }} />
      {children}
    </div>
  );
}

/* ─── Empty state ─────────────────────────────────────────────────────────── */
function EmptyState({ message }) {
  return (
    <div style={{
      display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
      height: '160px', gap: '12px',
    }}>
      <div style={{
        width: '40px', height: '40px', borderRadius: '10px',
        background: 'rgba(255,255,255,0.03)', border: '1px solid rgba(255,255,255,0.07)',
        display: 'flex', alignItems: 'center', justifyContent: 'center',
      }}>
        <Icons.TrendUp width={18} height={18} style={{ color: '#334155' }} />
      </div>
      <p style={{ fontSize: '13px', color: '#334155', textAlign: 'center' }}>{message}</p>
    </div>
  );
}

/* ─── Skeleton loader ─────────────────────────────────────────────────────── */
function Skeleton() {
  return (
    <div style={{ padding: '32px', display: 'flex', flexDirection: 'column', gap: '24px' }}>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '16px' }}>
        {[...Array(4)].map((_, i) => (
          <div key={i} className="shimmer" style={{ height: '100px', borderRadius: '16px' }} />
        ))}
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 2fr', gap: '16px' }}>
        <div className="shimmer" style={{ height: '260px', borderRadius: '20px' }} />
        <div className="shimmer" style={{ height: '260px', borderRadius: '20px' }} />
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
        <div className="shimmer" style={{ height: '220px', borderRadius: '20px' }} />
        <div className="shimmer" style={{ height: '220px', borderRadius: '20px' }} />
      </div>
    </div>
  );
}

/* ─── Main dashboard ──────────────────────────────────────────────────────── */
export default function TokenDashboard() {
  const [summary, setSummary] = useState(null);
  const [overview, setOverview] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError]     = useState(null);

  const fetchData = useCallback(async () => {
    try {
      const [s, o] = await Promise.all([getSavingsSummary(), getTokenOverview()]);
      setSummary(s.data);
      setOverview(o.data);
      setError(null);
    } catch {
      setError('Backend unreachable — start the FastAPI server on :8000');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchData();
    const id = setInterval(fetchData, 10000);
    return () => clearInterval(id);
  }, [fetchData]);

  if (loading) return <Skeleton />;

  if (error) {
    return (
      <div style={{ padding: '32px' }}>
        <div style={{
          background: 'rgba(244,63,94,0.06)', border: '1px solid rgba(244,63,94,0.2)',
          borderRadius: '16px', padding: '20px 24px',
          display: 'flex', alignItems: 'center', gap: '12px',
        }}>
          <Icons.Warning width={18} height={18} style={{ color: '#f43f5e', flexShrink: 0 }} />
          <p style={{ fontSize: '14px', color: '#fb7185' }}>{error}</p>
        </div>
      </div>
    );
  }

  const hl       = summary?.headline || {};
  const hourly   = overview?.hourly_burn || [];
  const models   = overview?.model_usage || [];
  const topRecs  = summary?.top_recommendations || [];

  const burnData = hourly.map((h) => ({
    time: h.hour?.split('T')[1] || h.hour?.slice(-5),
    Tokens: h.tokens,
    'Saved (¢)': parseFloat(((h.saved_usd || 0) * 100).toFixed(4)),
  }));

  const pieData = models.slice(0, 6).map((m) => ({
    name: m.display_name,
    value: m.tokens,
    pct: m.percentage_of_total_tokens,
  }));

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '28px' }}>

      {/* Page header */}
      <div className="animate-slide-up" style={{ animationDelay: '0s', opacity: 0 }}>
        <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', gap: '16px' }}>
          <div>
            <h1 style={{ fontSize: '26px', fontWeight: '800', color: '#f1f5f9', letterSpacing: '-0.5px', lineHeight: 1.2 }}>
              Token Analytics
            </h1>
            <p style={{ fontSize: '14px', color: '#475569', marginTop: '6px' }}>
              Real-time burn tracking · Cost visibility · Savings vs GPT-4 Turbo baseline
            </p>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexShrink: 0 }}>
            <div className="pulse-dot" style={{ width: '7px', height: '7px', borderRadius: '50%', background: '#10b981', boxShadow: '0 0 8px rgba(16,185,129,0.7)' }} />
            <span style={{ fontSize: '12px', color: '#475569' }}>Auto-refreshes every 10s</span>
          </div>
        </div>
      </div>

      {/* Stat cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '16px' }}>
        <StatCard label="Tokens Burned"       value={hl.tokens_burned || 0}                 icon={Icons.Fire}    delay="0.05s" />
        <StatCard label="Actual Cost"          value={hl.actual_cost_usd || 0}               icon={Icons.Coins}   prefix="$" decimals={4} delay="0.1s" />
        <StatCard label="Already Saved"        value={hl.already_saved_usd || 0}             icon={Icons.TrendUp} prefix="$" decimals={4} accent glow delay="0.15s" sub="vs GPT-4 Turbo baseline" />
        <StatCard label="More Savings Possible" value={hl.projected_additional_savings_usd || 0} icon={Icons.Sparkles} prefix="$" decimals={4} delay="0.2s" sub="if you follow recommendations" />
      </div>

      {/* Savings ring + burn chart */}
      <div style={{ display: 'grid', gridTemplateColumns: '300px 1fr', gap: '16px' }}>
        {/* Ring panel */}
        <Panel>
          <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '16px', height: '100%', justifyContent: 'center', padding: '8px 0' }}>
            <SavingsRing percentage={hl.savings_percentage || 0} />
            <div style={{ textAlign: 'center', padding: '0 8px' }}>
              <p style={{ fontSize: '13px', color: '#64748b', lineHeight: 1.5 }}>
                {summary?.message || 'Run an analysis to start tracking savings.'}
              </p>
            </div>
            <div style={{ display: 'flex', gap: '12px', width: '100%' }}>
              <div style={{ flex: 1, background: 'rgba(255,255,255,0.03)', borderRadius: '10px', padding: '10px', textAlign: 'center' }}>
                <p style={{ fontSize: '10px', color: '#334155', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.08em' }}>You paid</p>
                <p style={{ fontSize: '15px', fontWeight: '700', color: '#f1f5f9', fontFamily: 'monospace', marginTop: '4px' }}>${(hl.actual_cost_usd || 0).toFixed(4)}</p>
              </div>
              <div style={{ flex: 1, background: 'rgba(16,185,129,0.06)', border: '1px solid rgba(16,185,129,0.15)', borderRadius: '10px', padding: '10px', textAlign: 'center' }}>
                <p style={{ fontSize: '10px', color: '#047857', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.08em' }}>Saved</p>
                <p style={{ fontSize: '15px', fontWeight: '700', color: '#10b981', fontFamily: 'monospace', marginTop: '4px' }}>${(hl.already_saved_usd || 0).toFixed(4)}</p>
              </div>
            </div>
          </div>
        </Panel>

        {/* Burn chart */}
        <Panel>
          <SectionHeader title="Token Burn Over Time" sub="Hourly aggregation — tokens used and savings vs baseline" />
          {burnData.length === 0
            ? <EmptyState message="Run an analysis to see token burn over time" />
            : (
              <ResponsiveContainer width="100%" height={210}>
                <AreaChart data={burnData} margin={{ left: -10, right: 10 }}>
                  <defs>
                    <linearGradient id="gTokens" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%"  stopColor="#7c3aed" stopOpacity={0.35} />
                      <stop offset="95%" stopColor="#7c3aed" stopOpacity={0} />
                    </linearGradient>
                    <linearGradient id="gSaved" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%"  stopColor="#10b981" stopOpacity={0.3} />
                      <stop offset="95%" stopColor="#10b981" stopOpacity={0} />
                    </linearGradient>
                  </defs>
                  <XAxis dataKey="time" tick={{ fill: '#334155', fontSize: 11 }} axisLine={false} tickLine={false} />
                  <YAxis tick={{ fill: '#334155', fontSize: 11 }} axisLine={false} tickLine={false} />
                  <Tooltip content={<ChartTooltip />} />
                  <Area type="monotone" dataKey="Tokens"     stroke="#7c3aed" fill="url(#gTokens)" strokeWidth={2} dot={false} />
                  <Area type="monotone" dataKey="Saved (¢)" stroke="#10b981" fill="url(#gSaved)"  strokeWidth={2} dot={false} />
                </AreaChart>
              </ResponsiveContainer>
            )
          }
        </Panel>
      </div>

      {/* Model breakdown row */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
        {/* Donut */}
        <Panel>
          <SectionHeader title="Token Share by Model" sub="Which models are burning your tokens" />
          {pieData.length === 0
            ? <EmptyState message="No model data yet" />
            : (
              <div style={{ display: 'flex', alignItems: 'center', gap: '24px' }}>
                <ResponsiveContainer width={180} height={180} style={{ flexShrink: 0 }}>
                  <PieChart>
                    <Pie data={pieData} cx="50%" cy="50%" innerRadius={52} outerRadius={80} dataKey="value" paddingAngle={3} startAngle={90} endAngle={-270}>
                      {pieData.map((_, i) => <Cell key={i} fill={PALETTE[i % PALETTE.length]} strokeWidth={0} />)}
                    </Pie>
                    <Tooltip content={({ active, payload }) => active && payload?.[0] ? (
                      <div style={{ background: '#0d1117', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '10px', padding: '10px 14px' }}>
                        <p style={{ color: '#f1f5f9', fontSize: '12px', fontWeight: '600' }}>{payload[0].payload.name}</p>
                        <p style={{ color: '#64748b', fontSize: '11px' }}>{payload[0].value?.toLocaleString()} tokens</p>
                        <p style={{ color: PALETTE[0], fontSize: '11px' }}>{payload[0].payload.pct}%</p>
                      </div>
                    ) : null} />
                  </PieChart>
                </ResponsiveContainer>
                <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: '8px' }}>
                  {pieData.map((d, i) => (
                    <div key={i} style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                      <div style={{ width: '8px', height: '8px', borderRadius: '2px', background: PALETTE[i % PALETTE.length], flexShrink: 0 }} />
                      <span style={{ fontSize: '12px', color: '#94a3b8', flex: 1, minWidth: 0, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{d.name}</span>
                      <span style={{ fontSize: '11px', color: '#475569', fontFamily: 'monospace', flexShrink: 0 }}>{d.pct}%</span>
                    </div>
                  ))}
                </div>
              </div>
            )
          }
        </Panel>

        {/* Cost bar */}
        <Panel>
          <SectionHeader title="Cost by Model" sub="USD spent per model across all sessions" />
          {models.length === 0
            ? <EmptyState message="No cost data yet" />
            : (
              <ResponsiveContainer width="100%" height={180}>
                <BarChart data={models.slice(0, 6).map((m) => ({ name: m.display_name?.split(' ')[0], cost: m.cost_usd, calls: m.calls }))} margin={{ left: -15 }}>
                  <XAxis dataKey="name" tick={{ fill: '#334155', fontSize: 11 }} axisLine={false} tickLine={false} />
                  <YAxis tick={{ fill: '#334155', fontSize: 10 }} axisLine={false} tickLine={false} />
                  <Tooltip content={<ChartTooltip />} />
                  <Bar dataKey="cost" name="Cost (USD)" radius={[5, 5, 0, 0]} fill="url(#barGrad)" />
                  <defs>
                    <linearGradient id="barGrad" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="0%"   stopColor="#7c3aed" />
                      <stop offset="100%" stopColor="#4f46e5" />
                    </linearGradient>
                  </defs>
                </BarChart>
              </ResponsiveContainer>
            )
          }
        </Panel>
      </div>

      {/* Top recommendations */}
      {topRecs.length > 0 && (
        <Panel>
          <SectionHeader title="Top Savings Opportunities" sub="Switch these models to cut costs immediately" />
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
            {topRecs.map((rec, i) => (
              <div key={i} style={{
                display: 'flex', alignItems: 'center', justifyContent: 'space-between',
                background: 'rgba(255,255,255,0.02)', border: '1px solid rgba(255,255,255,0.06)',
                borderRadius: '12px', padding: '14px 18px', gap: '16px',
              }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '14px', flex: 1, minWidth: 0 }}>
                  <div style={{
                    width: '32px', height: '32px', borderRadius: '8px', flexShrink: 0,
                    background: 'rgba(124,58,237,0.1)', border: '1px solid rgba(124,58,237,0.2)',
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                    fontSize: '13px', fontWeight: '700', color: '#a78bfa',
                  }}>
                    {i + 1}
                  </div>
                  <div style={{ flex: 1, minWidth: 0 }}>
                    <span style={{ fontSize: '11px', color: '#475569', textTransform: 'capitalize', fontWeight: '500' }}>
                      {rec.task_type?.replace('_', ' ')}
                    </span>
                    <p style={{ fontSize: '13px', color: '#e2e8f0', marginTop: '2px' }}>
                      <span style={{ color: '#a78bfa' }}>{rec.current_model_name}</span>
                      <span style={{ color: '#334155', margin: '0 8px' }}>→</span>
                      <span style={{ color: '#34d399' }}>{rec.top_alternative?.display_name}</span>
                    </p>
                  </div>
                </div>
                <div style={{
                  display: 'flex', alignItems: 'center', gap: '16px', flexShrink: 0,
                }}>
                  <div style={{ textAlign: 'right' }}>
                    <p style={{ fontSize: '18px', fontWeight: '800', color: '#10b981', fontFamily: 'monospace' }}>
                      -{rec.projected_savings_pct}%
                    </p>
                    <p style={{ fontSize: '11px', color: '#334155' }}>${rec.projected_savings_usd?.toFixed(6)} saved</p>
                  </div>
                  <Icons.ArrowRight width={16} height={16} style={{ color: '#334155' }} />
                </div>
              </div>
            ))}
          </div>
        </Panel>
      )}
    </div>
  );
}
