import React, { useState } from 'react';
import { Send } from 'lucide-react';
import { api } from '../services/api';
import { DataBadge } from '../components/Common';

const STARTERS = [
  'What are the most congested areas?',
  'Which neighborhoods have high flood risk?',
  'What happens if rainfall increases by 40%?',
  'Which areas have the highest pollution?',
  'How can emergency response improve?',
];

export function AssistantView() {
  const [question, setQuestion] = useState('');
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: 'Ask about Hyderabad traffic, flood risk, air quality, energy demand, emergency routing, or percentage rainfall scenarios. Every reply labels its data provenance.',
      sources: ['SIMULATED'],
      highlights: [],
    },
  ]);
  const [loading, setLoading] = useState(false);

  const send = async (text) => {
    const q = (text ?? question).trim();
    if (!q || loading) return;
    setMessages((m) => [...m, { role: 'user', text: q }]);
    setQuestion('');
    setLoading(true);
    try {
      const res = await api.askAssistant(q);
      setMessages((m) => [
        ...m,
        {
          role: 'assistant',
          text: res.answer,
          sources: res.data_sources,
          highlights: res.highlights || [],
          note: res.provenance_note,
        },
      ]);
    } catch (e) {
      setMessages((m) => [...m, { role: 'assistant', text: `Error: ${e.message}`, sources: [] }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">AI City Assistant</h2>
        <div className="flex gap-2">
          <DataBadge source="SIMULATED" />
          <DataBadge source="PREDICTED" />
        </div>
      </div>

      <div className="flex flex-wrap gap-2">
        {STARTERS.map((s) => (
          <button
            key={s}
            onClick={() => send(s)}
            className="text-xs px-3 py-1.5 rounded-full border border-borderline bg-panel hover:border-cyan-500/50 text-slate-300 transition"
          >
            {s}
          </button>
        ))}
      </div>

      <div className="control-panel p-4 h-[420px] flex flex-col gap-3">
        <div className="flex-1 overflow-y-auto space-y-3 pr-1">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={`p-3 rounded-xl text-sm max-w-[88%] ${
                msg.role === 'user'
                  ? 'ml-auto bg-cyan-500/20 border border-cyan-500/30 text-white'
                  : 'bg-slate-900/80 border border-borderline text-slate-200'
              }`}
            >
              <p className="leading-relaxed">{msg.text}</p>
              {msg.sources?.length > 0 && (
                <div className="flex flex-wrap gap-1.5 mt-2">
                  {msg.sources.map((src) => (
                    <DataBadge key={src} source={src} />
                  ))}
                </div>
              )}
              {msg.highlights?.length > 0 && (
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 mt-2">
                  {msg.highlights.map((h) => (
                    <div key={h.zone} className="p-2 rounded bg-obsidian/70 border border-borderline text-xs">
                      <p className="text-white font-medium">{h.zone}</p>
                      <p className="text-cyan-300 font-mono">{h.metric}</p>
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}
        </div>

        <form
          onSubmit={(e) => {
            e.preventDefault();
            send();
          }}
          className="flex gap-2"
        >
          <input
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask about congestion, floods, AQI, energy, or rainfall scenarios..."
            className="flex-1 bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-cyan-400"
          />
          <button
            type="submit"
            disabled={loading}
            className="px-4 py-2 rounded-lg bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-semibold text-sm flex items-center gap-1.5"
          >
            <Send className="w-4 h-4" />
            Ask
          </button>
        </form>
      </div>
    </div>
  );
}
