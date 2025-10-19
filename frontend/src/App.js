import React, { useState } from 'react';
import axios from 'axios';
import { HelpCircle, Play, Cpu } from 'lucide-react';

const API_BASE = process.env.REACT_APP_API_BASE || 'http://127.0.0.1:5000';

function App() {
  const [num1, setNum1] = useState(3);
  const [num2, setNum2] = useState(-2);
  const [algorithm, setAlgorithm] = useState('standard');
  const [bits, setBits] = useState(8);
  const [result, setResult] = useState(null);
  const [explanations, setExplanations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const onMultiply = async () => {
    setLoading(true); setError(''); setResult(null); setExplanations([]);
    try {
      const { data } = await axios.post(`${API_BASE}/api/multiply`, { num1: Number(num1), num2: Number(num2), algorithm, bits: Number(bits) });
      setResult(data);

      // fetch explanations for each step
      const stepExplains = await Promise.all(
        (data.steps || []).map(async (s) => {
          try {
            const resp = await axios.post(`${API_BASE}/api/explain`, {
              operation_type: 'step',
              data: { step: s.step, action: s.action, description: s.description, detail: s.detail || '' }
            });
            return resp.data.explanation;
          } catch {
            return '';
          }
        })
      );
      setExplanations(stepExplains);
    } catch (e) {
      const msg = e?.response?.data?.error || e.message || 'Request failed';
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen">
      <header className="sticky top-0 z-10 border-b bg-white">
        <div className="mx-auto max-w-5xl px-4 py-3 flex items-center gap-2">
          <Cpu className="h-5 w-5" />
          <h1 className="font-semibold">AI-Powered Signed Multiplier Visualizer</h1>
        </div>
      </header>

      <main className="mx-auto max-w-5xl px-4 py-6 grid gap-6 md:grid-cols-5">
        <section className="md:col-span-3 space-y-4">
          <div className="panel p-4">
            <div className="grid gap-4 md:grid-cols-2">
              <div>
                <label className="label">First Number (signed)</label>
                <input className="input" type="number" value={num1} onChange={(e)=>setNum1(e.target.value)} />
              </div>
              <div>
                <label className="label">Second Number (signed)</label>
                <input className="input" type="number" value={num2} onChange={(e)=>setNum2(e.target.value)} />
              </div>
              <div>
                <label className="label">Algorithm</label>
                <select className="select" value={algorithm} onChange={(e)=>setAlgorithm(e.target.value)}>
                  <option value="standard">Two's Complement (Standard)</option>
                  <option value="booths">Booth's Algorithm</option>
                </select>
              </div>
              <div>
                <label className="label">Bit Width</label>
                <select className="select" value={bits} onChange={(e)=>setBits(e.target.value)}>
                  <option value={8}>8-bit</option>
                  <option value={16}>16-bit</option>
                </select>
              </div>
            </div>
            <div className="mt-4 flex items-center gap-3">
              <button className="btn" onClick={onMultiply} disabled={loading}>
                <Play className="mr-2 h-4 w-4" /> {loading ? 'Computing…' : 'Multiply'}
              </button>
              {error && <span className="text-sm text-red-600">{error}</span>}
            </div>
          </div>

          <div className="space-y-3">
            {(result?.steps || []).map((s, idx) => (
              <div key={idx} className="step-card animate-fade-in-up">
                <div className="flex items-start justify-between">
                  <div>
                    <div className="text-xs uppercase text-neutral-500">Step {s.step}</div>
                    <div className="font-medium">{s.description}</div>
                  </div>
                  <div className="text-xs rounded bg-neutral-100 px-2 py-1">{s.action}</div>
                </div>

                <div className="mt-2 grid gap-2 text-sm md:grid-cols-2">
                  {s.binary1 && <div>
                    <div className="text-neutral-500">Binary 1</div>
                    <div className="font-mono">{s.binary1}</div>
                  </div>}
                  {s.binary2 && <div>
                    <div className="text-neutral-500">Binary 2</div>
                    <div className="font-mono">{s.binary2}</div>
                  </div>}
                  {s.partial_value !== undefined && <div>
                    <div className="text-neutral-500">Partial</div>
                    <div className="font-mono">{s.partial_value}</div>
                  </div>}
                  {s.running_total !== undefined && <div>
                    <div className="text-neutral-500">Running total</div>
                    <div className="font-mono">{s.running_total}</div>
                  </div>}
                  {s.result_binary && <div className="md:col-span-2">
                    <div className="text-neutral-500">Result (binary)</div>
                    <div className="font-mono break-all">{s.result_binary}</div>
                  </div>}
                </div>

                {explanations[idx] && (
                  <div className="mt-3 rounded-md bg-neutral-50 p-3 text-sm">
                    <div className="flex items-center gap-2 text-neutral-600">
                      <HelpCircle className="h-4 w-4" />
                      <span className="font-medium">AI Explanation</span>
                    </div>
                    <div className="mt-2 whitespace-pre-wrap">{explanations[idx]}</div>
                  </div>
                )}
              </div>
            ))}
          </div>
        </section>

        <aside className="md:col-span-2 space-y-3">
          <div className="panel p-4">
            <div className="text-sm text-neutral-600">Summary</div>
            <div className="mt-2">
              {result ? (
                <div className="space-y-2">
                  <div className="text-sm">Algorithm: <span className="font-medium">{result.algorithm}</span></div>
                  <div className="text-sm">Bits: <span className="font-mono">{result.bits}</span></div>
                  <div className="text-sm">Result (decimal): <span className="font-mono">{result.result_decimal}</span></div>
                  <div className="text-sm">Result (binary): <span className="font-mono break-all">{result.result_binary}</span></div>
                </div>
              ) : (
                <div className="text-sm text-neutral-500">Enter values and click Multiply to see steps.</div>
              )}
            </div>
          </div>

          <div className="panel p-4">
            <div className="text-sm text-neutral-600">How it works</div>
            <p className="mt-2 text-sm text-neutral-700">
              Visualizes signed multiplication using two's complement or Booth's algorithm.
            </p>
          </div>
        </aside>
      </main>

      <footer className="border-t bg-white">
        <div className="mx-auto max-w-5xl px-4 py-4 text-xs text-neutral-500">
          Built for educational use.
        </div>
      </footer>
    </div>
  );
}

export default App;
