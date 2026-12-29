import React, { useState } from 'react';
import { api } from '../services/api';
import { DataBadge } from '../components/Common';
import { riskBadgeClass } from '../utils/metrics';

/** Interactive ML Forecast View querying Scikit-learn prediction endpoints. */
export function ForecastView({ zones = [] }) {
  const [zoneCode, setZoneCode] = useState('HITEC');
  const [horizon, setHorizon] = useState(3);
  const [rain, setRain] = useState('');
  const [vehicleMult, setVehicleMult] = useState(1.0);
  const [forecast, setForecast] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const runForecast = async () => {
    setLoading(true);
    setError('');
    try {
      const payload = {
        zone_code: zoneCode,
        horizon_hours: Number(horizon),
        vehicle_multiplier: Number(vehicleMult),
      };
      if (rain !== '') payload.rainfall_mm_hr = Number(rain);
      const data = await api.forecast(payload);
      setForecast(data);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">ML Horizon Forecaster</h2>
        <DataBadge source="PREDICTED" />
      </div>

      {error && <div className="control-panel p-3 text-rose-300 text-sm">{error}</div>}

      <div className="control-panel p-4 grid grid-cols-1 md:grid-cols-4 gap-3 items-end">
        <label className="block text-xs text-slate-400">
          Zone
          <select
            className="mt-1 w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
            value={zoneCode}
            onChange={(e) => setZoneCode(e.target.value)}
          >
            {zones.map((z) => (
              <option key={z.code} value={z.code}>{z.name}</option>
            ))}
          </select>
        </label>
        <label className="block text-xs text-slate-400">
          Horizon (hours)
          <input
            type="number"
            min={1}
            max={48}
            value={horizon}
            onChange={(e) => setHorizon(e.target.value)}
            className="mt-1 w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
          />
        </label>
        <label className="block text-xs text-slate-400">
          Vehicle Multiplier ({vehicleMult.toFixed(2)}x)
          <input
            type="range"
            min={0.5}
            max={2.5}
            step={0.1}
            value={vehicleMult}
            onChange={(e) => setVehicleMult(Number(e.target.value))}
            className="mt-2 w-full accent-cyan-400"
          />
        </label>
        <label className="block text-xs text-slate-400">
          Override Rain (mm/hr)
          <input
            type="number"
            min={0}
            max={150}
            placeholder="Use current"
            value={rain}
            onChange={(e) => setRain(e.target.value)}
            className="mt-1 w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
          />
        </label>
        <button
          onClick={runForecast}
          disabled={loading}
          className="md:col-span-4 py-2 rounded-lg bg-violet-500 hover:bg-violet-400 text-white font-semibold text-sm"
        >
          {loading ? 'Generating Forecast...' : 'Generate Multi-Model Forecast'}
        </button>
      </div>

      {forecast && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {['traffic', 'flood', 'pollution', 'energy'].map((key) => {
            const item = forecast[key];
            return (
              <div key={key} className="control-panel p-4 space-y-2">
                <div className="flex items-center justify-between">
                  <span className="text-xs uppercase font-semibold text-cyan-300">{key}</span>
                  <span className={`px-2 py-0.5 text-[10px] rounded-full border uppercase ${riskBadgeClass(item.risk_level)}`}>
                    {item.risk_level}
                  </span>
                </div>
                <p className="text-2xl font-mono text-white">{item.predicted_value}</p>
                <p className="text-xs text-slate-400">
                  ±{item.uncertainty_std} · conf {Math.round(item.confidence * 100)}%
                </p>
                <DataBadge source="PREDICTED" />
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
