'use client';

import { useState } from 'react';
import { analyzeSync } from '../../lib/api';
import TokenResultCard from '../token/TokenResultCard';
import { Icons } from '../ui/Icons';

const EXAMPLES = [
  "Analyze NVIDIA's competitive position in the AI chip market",
  "What are the key trends shaping the SaaS industry in 2025?",
  "Compare OpenAI vs Anthropic vs Google in the enterprise LLM market",
  "Identify risks and opportunities in the autonomous vehicle sector",
];

const WORKFLOW_STEPS = [
  { id: 'plan',     label: 'Planning',    desc: 'Decomposing your query into tasks',     icon: Icons.Brain   },
  { id: 'research', label: 'Research',    desc: 'Gathering information from sources',    icon: Icons.Zap     },
  { id: 'analyze',  label: 'Analysis',    desc: 'SWOT, trends, risks & sentiment',       icon: Icons.TrendUp },
  { id: 'report',   label: 'Report',      desc: 'Generating structured report',          icon: Icons.Document},
];

export default function AnalysisPanel({ onSessionComplete }) {
  const [query,   setQuery]   = useState('');
  const [loading, setLoading] = useState(false);
  const [result,  setResult]  = useState(null);
  const [error,   setError]   = useState(null);
  const [stepIdx, setStepIdx] = useState(-1);

  const handleSubmit = async (e) => {
    e?.preventDefault();
    if (!query.trim() || loading) return;
    setLoading(true); setError(null); setResult(null); setStepIdx(0);

    let s = 0;
    const timer = setInterval(() => { s = Math.min(s + 1, WORKFLOW_STEPS.length - 1); setStepIdx(s); }, 2800);

    try {
      const res = await analyzeSync(query);
      setResult(res.data);
      if (res.data?.session_id) onSessionComplete?.(res.data.session_id);
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'Analysis failed. Make sure the backend is running.');
    } finally {
      clearInterval(timer);
      setStepIdx(-1);
      setLoading(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '28px', maxWidth: '860px' }}>
      {/* Header */}
      <div className="animate-slide-up" style={{ opacity: 0 }}>
        <h1 style={{ fontSize: '26px', fontWeight: '800', color: '#f1f5f9', letterSpacing: '-0.5px' }}>
          Run Analysis
        </h1>
        <p style={{ fontSize: '14px', color: '#475569', marginTop: '6px' }}>
          Every LLM call is token-tracked. See exactly what burned and what you saved — in real time.
        </p>
      </div>

      {/* Query form */}
      <div className="animate-slide-up delay-100" style={{ opacity: 0 }}>
        <form onSubmit={handleSubmit}>
          <div style={{
            background: 'rgba(255,255,255,0.025)', border: '1px solid rgba(255,255,255,0.08)',
            borderRadius: '20px', overflow: 'hidden',
            boxShadow: '0 4px 24px rgba(0,0,0,0.3)',
          }}>
            {/* Top shine */}
            <div style={{ height: '1px', background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.07), transparent)' }} />

            <div style={{ padding: '24px' }}>
              <label style={{ display: 'block', fontSize: '11px', fontWeight: '700', color: '#475569', textTransform: 'uppercase', letterSpacing: '0.1em', marginBottom: '12px' }}>
                Research Query
              </label>
              <textarea
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onKeyDown={(e) => { if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) handleSubmit(); }}
                rows={4}
                placeholder="e.g. Analyze NVIDIA's competitive position in the AI chip market..."
                style={{
                  width: '100%', background: 'rgba(255,255,255,0.03)',
                  color: '#e2e8f0', fontSize: '15px', lineHeight: '1.6',
                  borderRadius: '12px', padding: '14px 16px',
                  border: '1px solid rgba(255,255,255,0.07)',
                  outline: 'none', resize: 'none', fontFamily: 'inherit',
                  transition: 'border-color 0.2s',
                  boxSizing: 'border-box',
                }}
                onFocus={(e) => e.target.style.borderColor = 'rgba(124,58,237,0.5)'}
                onBlur={(e)  => e.target.style.borderColor = 'rgba(255,255,255,0.07)'}
              />

              {/* Example chips */}
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px', marginTop: '12px' }}>
                {EXAMPLES.map((q, i) => (
                  <button key={i} type="button" onClick={() => setQuery(q)}
                    style={{
                      fontSize: '12px', color: '#475569', background: 'rgba(255,255,255,0.03)',
                      border: '1px solid rgba(255,255,255,0.07)', borderRadius: '20px',
                      padding: '5px 12px', cursor: 'pointer', fontFamily: 'inherit',
                      transition: 'all 0.2s',
                    }}
                    onMouseEnter={(e) => { e.target.style.color = '#a78bfa'; e.target.style.borderColor = 'rgba(124,58,237,0.4)'; }}
                    onMouseLeave={(e) => { e.target.style.color = '#475569'; e.target.style.borderColor = 'rgba(255,255,255,0.07)'; }}
                  >
                    {q.slice(0, 42)}…
                  </button>
                ))}
              </div>

              {/* Submit */}
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginTop: '16px' }}>
                <p style={{ fontSize: '12px', color: '#334155' }}>⌘ + Enter to submit</p>
                <button type="submit" disabled={loading || !query.trim()}
                  style={{
                    display: 'flex', alignItems: 'center', gap: '8px',
                    padding: '10px 24px', borderRadius: '12px', border: 'none',
                    fontFamily: 'inherit', fontWeight: '600', fontSize: '14px',
                    cursor: loading || !query.trim() ? 'not-allowed' : 'pointer',
                    background: loading || !query.trim()
                      ? 'rgba(255,255,255,0.05)'
                      : 'linear-gradient(135deg, #7c3aed, #4f46e5)',
                    color: loading || !query.trim() ? '#334155' : '#fff',
                    boxShadow: loading || !query.trim() ? 'none' : '0 0 20px rgba(124,58,237,0.35)',
                    transition: 'all 0.2s',
                  }}>
                  {loading
                    ? <><Icons.Loader width={16} height={16} className="animate-spin" style={{ color: 'currentColor' }} /> Running…</>
                    : <><Icons.Zap width={16} height={16} /> Start Analysis</>
                  }
                </button>
              </div>
            </div>
          </div>
        </form>
      </div>

      {/* Workflow progress */}
      {loading && (
        <div style={{
          background: 'rgba(124,58,237,0.06)', border: '1px solid rgba(124,58,237,0.2)',
          borderRadius: '16px', padding: '20px 24px',
        }}>
          <p style={{ fontSize: '12px', color: '#7c3aed', fontWeight: '600', marginBottom: '16px', textTransform: 'uppercase', letterSpacing: '0.08em' }}>
            Workflow in progress
          </p>
          <div style={{ display: 'flex', gap: '8px' }}>
            {WORKFLOW_STEPS.map((step, i) => {
              const done    = i < stepIdx;
              const active  = i === stepIdx;
              const pending = i > stepIdx;
              return (
                <div key={step.id} style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '8px' }}>
                  <div style={{
                    width: '40px', height: '40px', borderRadius: '10px',
                    background: done   ? 'rgba(16,185,129,0.15)' :
                                active ? 'rgba(124,58,237,0.2)'  : 'rgba(255,255,255,0.03)',
                    border: `1px solid ${done ? 'rgba(16,185,129,0.3)' : active ? 'rgba(124,58,237,0.4)' : 'rgba(255,255,255,0.07)'}`,
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                    transition: 'all 0.4s',
                  }}>
                    {done
                      ? <Icons.Check   width={16} height={16} style={{ color: '#10b981' }} />
                      : <step.icon width={16} height={16} style={{ color: active ? '#a78bfa' : '#334155' }} />
                    }
                  </div>
                  <div style={{ textAlign: 'center' }}>
                    <p style={{ fontSize: '11px', fontWeight: '600', color: active ? '#a78bfa' : done ? '#10b981' : '#334155' }}>
                      {step.label}
                    </p>
                  </div>
                </div>
              );
            })}
          </div>
          <div style={{ marginTop: '16px', height: '3px', background: 'rgba(255,255,255,0.05)', borderRadius: '3px', overflow: 'hidden' }}>
            <div style={{
              height: '100%', borderRadius: '3px',
              background: 'linear-gradient(90deg, #7c3aed, #10b981)',
              width: `${((stepIdx + 1) / WORKFLOW_STEPS.length) * 100}%`,
              transition: 'width 0.8s cubic-bezier(0.34, 1.56, 0.64, 1)',
              boxShadow: '0 0 10px rgba(124,58,237,0.5)',
            }} />
          </div>
        </div>
      )}

      {/* Error */}
      {error && (
        <div style={{
          display: 'flex', alignItems: 'center', gap: '12px',
          background: 'rgba(244,63,94,0.06)', border: '1px solid rgba(244,63,94,0.2)',
          borderRadius: '14px', padding: '16px 20px',
        }}>
          <Icons.Warning width={18} height={18} style={{ color: '#f43f5e', flexShrink: 0 }} />
          <p style={{ fontSize: '14px', color: '#fb7185' }}>{error}</p>
        </div>
      )}

      {/* Results */}
      {result && <AnalysisResults result={result} />}
    </div>
  );
}

function AnalysisResults({ result }) {
  const tokenSummary = result?.token_analytics?.summary;
  const report       = result?.report;
  const analysis     = result?.analysis;
  const recs         = result?.token_analytics?.recommendations || [];
  const [activeSection, setActiveSection] = useState('report');

  const tabs = [
    { id: 'report',   label: 'Report',          show: !!report?.content },
    { id: 'analysis', label: 'Analysis Data',   show: !!analysis },
    { id: 'tokens',   label: 'Token Breakdown', show: !!tokenSummary },
  ].filter(t => t.show);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }} className="animate-slide-up" >
      {/* Token summary card */}
      {tokenSummary && <TokenResultCard summary={tokenSummary} sessionId={result.session_id} />}

      {/* Content tabs */}
      <div style={{
        background: 'rgba(255,255,255,0.025)', border: '1px solid rgba(255,255,255,0.07)',
        borderRadius: '20px', overflow: 'hidden',
        boxShadow: '0 4px 24px rgba(0,0,0,0.3)',
      }}>
        {/* Tab bar */}
        <div style={{
          display: 'flex', borderBottom: '1px solid rgba(255,255,255,0.07)',
          padding: '0 20px',
        }}>
          {tabs.map(t => (
            <button key={t.id} onClick={() => setActiveSection(t.id)}
              style={{
                padding: '14px 16px', border: 'none', background: 'transparent',
                fontFamily: 'inherit', fontSize: '13px', fontWeight: '600',
                color: activeSection === t.id ? '#a78bfa' : '#475569',
                cursor: 'pointer', position: 'relative',
                borderBottom: activeSection === t.id ? '2px solid #7c3aed' : '2px solid transparent',
                marginBottom: '-1px', transition: 'color 0.2s',
              }}>
              {t.label}
            </button>
          ))}
        </div>

        {/* Report content */}
        {activeSection === 'report' && report?.content && (
          <div style={{ padding: '28px' }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '20px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                <Icons.Document width={16} height={16} style={{ color: '#7c3aed' }} />
                <span style={{ fontSize: '14px', fontWeight: '600', color: '#e2e8f0' }}>{report.title}</span>
              </div>
              <span style={{ fontSize: '11px', color: '#334155', background: 'rgba(255,255,255,0.04)', padding: '4px 10px', borderRadius: '20px', border: '1px solid rgba(255,255,255,0.07)' }}>
                {report.word_count} words
              </span>
            </div>
            <div className="prose-dark" style={{ fontSize: '14px' }}>
              {report.content.split('\n').map((line, i) => {
                if (line.startsWith('# '))  return <h1 key={i}>{line.slice(2)}</h1>;
                if (line.startsWith('## ')) return <h2 key={i}>{line.slice(3)}</h2>;
                if (line.startsWith('### '))return <h3 key={i}>{line.slice(4)}</h3>;
                if (line.startsWith('- ') || line.startsWith('* ')) return <li key={i} style={{ marginLeft: '20px', color: '#94a3b8', marginTop: '4px' }}>{line.slice(2)}</li>;
                if (line.match(/^\d+\. /)) return <li key={i} style={{ marginLeft: '20px', color: '#94a3b8', marginTop: '4px', listStyleType: 'decimal' }}>{line.replace(/^\d+\. /, '')}</li>;
                if (line.trim() === '') return <div key={i} style={{ height: '8px' }} />;
                return <p key={i} style={{ color: '#94a3b8', lineHeight: '1.7', marginTop: '6px' }}>{line}</p>;
              })}
            </div>
          </div>
        )}

        {/* Analysis data */}
        {activeSection === 'analysis' && analysis && (
          <div style={{ padding: '28px', display: 'flex', flexDirection: 'column', gap: '20px' }}>
            {analysis.swot && (
              <div>
                <p style={{ fontSize: '12px', fontWeight: '700', color: '#475569', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '12px' }}>SWOT Analysis</p>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px' }}>
                  {Object.entries(analysis.swot).map(([key, items]) => (
                    <div key={key} style={{ background: 'rgba(255,255,255,0.02)', border: '1px solid rgba(255,255,255,0.06)', borderRadius: '12px', padding: '14px' }}>
                      <p style={{ fontSize: '11px', fontWeight: '700', textTransform: 'capitalize', marginBottom: '8px', color: key === 'strengths' ? '#10b981' : key === 'weaknesses' ? '#f43f5e' : key === 'opportunities' ? '#0ea5e9' : '#f59e0b' }}>
                        {key}
                      </p>
                      {(Array.isArray(items) ? items : []).map((item, i) => (
                        <div key={i} style={{ display: 'flex', gap: '8px', marginBottom: '4px' }}>
                          <div style={{ width: '4px', height: '4px', borderRadius: '50%', background: '#334155', marginTop: '6px', flexShrink: 0 }} />
                          <p style={{ fontSize: '12px', color: '#64748b', lineHeight: 1.5 }}>{item}</p>
                        </div>
                      ))}
                    </div>
                  ))}
                </div>
              </div>
            )}
            {analysis.sentiment && (
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <p style={{ fontSize: '12px', color: '#475569' }}>Sentiment:</p>
                <span style={{ fontSize: '13px', fontWeight: '600', color: '#10b981', background: 'rgba(16,185,129,0.1)', padding: '4px 12px', borderRadius: '20px', border: '1px solid rgba(16,185,129,0.2)' }}>
                  {analysis.sentiment?.replace('_', ' ')}
                </span>
              </div>
            )}
          </div>
        )}

        {/* Token breakdown */}
        {activeSection === 'tokens' && tokenSummary && (
          <div style={{ padding: '28px' }}>
            <p style={{ fontSize: '12px', fontWeight: '700', color: '#475569', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>Per-Agent Breakdown</p>
            {Object.entries(result?.token_analytics?.agent_breakdown || {}).map(([agent, data]) => (
              <div key={agent} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '12px 0', borderBottom: '1px solid rgba(255,255,255,0.05)' }}>
                <div>
                  <p style={{ fontSize: '13px', fontWeight: '600', color: '#e2e8f0' }}>{agent}</p>
                  <p style={{ fontSize: '11px', color: '#334155', marginTop: '2px' }}>{data.models?.join(', ')}</p>
                </div>
                <div style={{ display: 'flex', gap: '24px', textAlign: 'right' }}>
                  <div><p style={{ fontSize: '12px', fontWeight: '600', color: '#f1f5f9', fontFamily: 'monospace' }}>{data.total_tokens?.toLocaleString()}</p><p style={{ fontSize: '10px', color: '#334155' }}>tokens</p></div>
                  <div><p style={{ fontSize: '12px', fontWeight: '600', color: '#f1f5f9', fontFamily: 'monospace' }}>${data.cost_usd?.toFixed(6)}</p><p style={{ fontSize: '10px', color: '#334155' }}>cost</p></div>
                  <div><p style={{ fontSize: '12px', fontWeight: '600', color: '#10b981', fontFamily: 'monospace' }}>${data.saved_usd?.toFixed(6)}</p><p style={{ fontSize: '10px', color: '#334155' }}>saved</p></div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Inline recommendations */}
      {recs.length > 0 && (
        <div style={{
          background: 'rgba(16,185,129,0.04)', border: '1px solid rgba(16,185,129,0.15)',
          borderRadius: '16px', padding: '20px 24px',
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '14px' }}>
            <Icons.Sparkles width={15} height={15} style={{ color: '#10b981' }} />
            <p style={{ fontSize: '13px', fontWeight: '600', color: '#10b981' }}>Model Recommendations for This Run</p>
          </div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
            {recs.map((rec, i) => (
              <div key={i} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: '12px' }}>
                <div style={{ display: 'flex', gap: '10px', flex: 1, alignItems: 'center' }}>
                  <span style={{ fontSize: '11px', color: '#334155', background: 'rgba(255,255,255,0.04)', padding: '3px 8px', borderRadius: '6px', flexShrink: 0, textTransform: 'capitalize' }}>
                    {rec.task_type?.replace('_', ' ')}
                  </span>
                  <span style={{ fontSize: '13px', color: '#a78bfa' }}>{rec.current_model_name}</span>
                  <Icons.ArrowRight width={14} height={14} style={{ color: '#334155', flexShrink: 0 }} />
                  <span style={{ fontSize: '13px', color: '#34d399' }}>{rec.top_alternative?.display_name}</span>
                </div>
                <span style={{ fontSize: '14px', fontWeight: '700', color: '#10b981', flexShrink: 0 }}>-{rec.projected_savings_pct}%</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
