import React, { useState } from 'react';
import { BarChart, Bar, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { api } from '../services/api';
import { DataBadge } from '../components/Common';
import { formatDelta, riskBadgeClass } from '../utils/metrics';

export function SimulationLab() {
  const [name, setName] = useState('Monsoon Surge + Traffic');
  const [params, setParams] = useState({
    rainfall_multiplier: 1.4,
    vehicle_multiplier: 1.25,
    population_multiplier: 1.1,
    energy_multiplier: 1.15,
    emission_multiplier: 1.2,
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleRun = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await api.runSimulation({ name, ...params, save: true });
      setResult(data);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  const chartData = result
    ? [
        { metric: 'Congestion', Baseline: result.baseline.avg_congestion, Predicted: result.predicted.avg_congestion },
        { metric: 'Waterlog (cm)', Baseline: result.baseline.avg_waterlogging_cm, Predicted: result.predicted.avg_waterlogging_cm },
        { metric: 'AQI', Baseline: result.baseline.avg_aqi, Predicted: result.predicted.avg_aqi },
      ]
    : [];

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">Scenario Simulation Engine</h2>
        <div className="flex gap-2">
          <DataBadge source="SIMULATED" />
          <DataBadge source="PREDICTED" />
        </div>
      </div>

      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="control-panel p-4 space-y-3">
          <label className="block text-xs text-slate-400">
            Scenario Name
            <input
              className="mt-1 w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </label>
          {[
            ['rainfall_multiplier', 'Rainfall Intensity', 0, 3.5],
            ['vehicle_multiplier', 'Vehicle Count', 0.3, 2.5],
            ['population_multiplier', 'Population Density', 0.6, 2.0],
            ['energy_multiplier', 'Energy Consumption', 0.4, 2.5],
            ['emission_multiplier', 'Pollution Emissions', 0.3, 2.5],
          ].map(([key, label, min, max]) => (
            <label key={key} className="block text-xs text-slate-300">
              <div className="flex justify-between mb-1">
                <span>{label}</span>
                <span className="font-mono text-cyan-300">{params[key].toFixed(2)}x</span>
              </div>
              <input
                type="range"
                min={min}
                max={max}
                step={0.05}
                value={params[key]}
                onChange={(e) => setParams((p) => ({ ...p, [key]: Number(e.target.value) }))}
                className="w-full accent-cyan-400"
              />
            </label>
          ))}
          <button
            onClick={handleRun}
            disabled={loading}
            className="w-full py-2.5 rounded-lg bg-violet-500 hover:bg-violet-400 disabled:opacity-50 text-white font-semibold text-sm transition"
          >
            {loading ? 'Running ML Simulation...' : 'Run & Save Scenario'}
          </button>
        </div>

        <div className="lg:col-span-2 control-panel p-4 space-y-4">
          {!result ? (
            <div className="h-64 flex items-center justify-center text-slate-400 text-sm">
              Adjust multipliers and run a scenario to compare Baseline vs ML-Predicted outcomes.
            </div>
          ) : (
            <>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
                {[
                  ['Congestion', formatDelta(result.deltas.congestion_pct)],
                  ['Waterlogging', formatDelta(result.deltas.waterlogging_pct)],
                  ['AQI', formatDelta(result.deltas.aqi_pct)],
                  ['Energy MW', formatDelta(result.deltas.energy_pct)],
                ].map(([label, delta]) => (
                  <div key={label} className="p-3 rounded-lg bg-slate-900/70 border border-borderline">
                    <p className="text-[11px] uppercase text-slate-400">{label}</p>
                    <p className="text-lg font-mono text-cyan-300">{delta}</p>
                  </div>
                ))}
              </div>
              <div className="flex items-center justify-between text-sm">
                <span className="text-slate-300">Overall Risk Score: <strong className="font-mono text-white">{result.overall_risk_score}/100</strong></span>
                <span className={`px-2.5 py-0.5 text-xs rounded-full border uppercase ${riskBadgeClass(result.risk_grade)}`}>
                  {result.risk_grade}
                </span>
              </div>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={chartData}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1b2842" />
                    <XAxis dataKey="metric" stroke="#94a3b8" fontSize={12} />
                    <YAxis stroke="#94a3b8" fontSize={12} />
                    <Tooltip contentStyle={{ background: '#0c1322', border: '1px solid #1b2842' }} />
                    <Legend />
                    <Bar dataKey="Baseline" fill="#38bdf8" radius={[6, 6, 0, 0]} />
                    <Bar dataKey="Predicted" fill="#a78bfa" radius={[6, 6, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
