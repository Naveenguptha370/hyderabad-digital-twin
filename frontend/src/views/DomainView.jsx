import React from 'react';
import {
  BarChart,
  Bar,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { DataBadge } from '../components/Common';
import { riskBadgeClass } from '../utils/metrics';

export function DomainView({ mode, zones = [] }) {
  const config = {
    traffic: {
      title: 'Intelligent Traffic Prediction',
      unit: 'Congestion /100',
      color: '#22d3ee',
      value: (z) => z.traffic.congestion_index,
      detail: (z) => `${z.traffic.vehicle_count} vehicles · ${z.traffic.avg_speed_kmph} km/h`,
      risk: (z) => (z.traffic.congestion_index >= 80 ? 'critical' : z.traffic.congestion_index >= 62 ? 'high' : 'moderate'),
    },
    flood: {
      title: 'AI Flood Prediction & Drainage',
      unit: 'Depth (cm)',
      color: '#38bdf8',
      value: (z) => z.flood.waterlogging_depth_cm,
      detail: (z) => `${z.flood.rainfall_mm_hr} mm/hr · drainage ${z.flood.drainage_load_ratio}`,
      risk: (z) => z.flood.flood_risk_level,
    },
    pollution: {
      title: 'Air Pollution Intelligence',
      unit: 'AQI',
      color: '#f59e0b',
      value: (z) => z.pollution.aqi,
      detail: (z) => `PM2.5 ${z.pollution.pm25} · PM10 ${z.pollution.pm10} · NO2 ${z.pollution.no2}`,
      risk: (z) => (z.pollution.aqi >= 220 ? 'critical' : z.pollution.aqi >= 150 ? 'high' : 'moderate'),
    },
    energy: {
      title: 'Smart Energy Management',
      unit: 'Demand (MW)',
      color: '#10b981',
      value: (z) => z.energy.demand_mw,
      detail: (z) => `Solar ${z.energy.solar_mw} MW · load ${Math.round(z.energy.load_factor * 100)}%`,
      risk: (z) => (z.energy.load_factor >= 0.9 ? 'critical' : z.energy.load_factor >= 0.78 ? 'high' : 'low'),
    },
  }[mode];

  const chartData = [...zones]
    .map((z) => ({
      name: z.code,
      fullName: z.name,
      value: config.value(z),
      detail: config.detail(z),
      risk: config.risk(z),
    }))
    .sort((a, b) => b.value - a.value);

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-xl font-semibold text-white">{config.title}</h2>
        <DataBadge source="SIMULATED" />
      </div>

      <div className="control-panel p-4">
        <p className="text-xs text-slate-400 mb-3">Zone Comparison ({config.unit})</p>
        <div className="w-full h-72">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1b2842" />
              <XAxis dataKey="name" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip
                contentStyle={{ background: '#0c1322', border: '1px solid #1b2842', borderRadius: 8 }}
              />
              <Bar dataKey="value" fill={config.color} radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="control-panel p-4 overflow-x-auto">
        <table className="w-full text-sm text-left">
          <thead className="text-xs uppercase text-slate-400 border-b border-borderline">
            <tr>
              <th className="py-2 pr-4">Zone</th>
              <th className="py-2 pr-4">{config.unit}</th>
              <th className="py-2 pr-4">Telemetry Details</th>
              <th className="py-2">Risk</th>
            </tr>
          </thead>
          <tbody>
            {chartData.map((row) => (
              <tr key={row.name} className="border-b border-borderline/60 hover:bg-slate-800/30">
                <td className="py-2.5 pr-4 text-white font-medium">{row.fullName}</td>
                <td className="py-2.5 pr-4 font-mono text-cyan-300">{row.value}</td>
                <td className="py-2.5 pr-4 text-slate-300">{row.detail}</td>
                <td className="py-2.5">
                  <span className={`px-2 py-0.5 text-xs rounded-full border uppercase ${riskBadgeClass(row.risk)}`}>
                    {row.risk}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
