import React, { useEffect, useState } from 'react';
import {
  Activity,
  AlertTriangle,
  Bot,
  Box,
  Car,
  CloudRain,
  Cpu,
  Database,
  Flame,
  GitCompare,
  LayoutDashboard,
  Leaf,
  Lightbulb,
  Lock,
  Map as MapIcon,
  Menu,
  Sliders,
  Sparkles,
  TrendingUp,
  Wind,
  Zap,
} from 'lucide-react';
import { api, buildWsUrl } from './services/api';
import { DataBadge, KpiCard } from './components/Common';
import { AuthModal } from './components/AuthModal';
import { CityTwin3D } from './components/CityTwin3D';
import { CityMapOSM } from './components/CityMapOSM';
import { DomainView } from './views/DomainView';
import { EmergencyView } from './views/EmergencyView';
import { SimulationLab } from './views/SimulationLab';
import { AssistantView } from './views/AssistantView';
import { ForecastView } from './views/ForecastView';
import { AlertsView } from './views/AlertsView';
import { CompareView } from './views/CompareView';
import { ExplainabilityView } from './views/ExplainabilityView';
import { AdvisorsView } from './views/AdvisorsView';
import { PlanningView } from './views/PlanningView';
import { DbDiagnosticsView } from './views/DbDiagnosticsView';
import { ModelsView } from './views/ModelsView';
import { computeOverallStatus, riskBadgeClass } from './utils/metrics';

const NAV = [
  { id: 'overview', label: 'Control Center', icon: LayoutDashboard },
  { id: 'city3d', label: '3D Digital Twin', icon: Box },
  { id: 'osm', label: 'OpenStreetMap', icon: MapIcon },
  { id: 'traffic', label: 'Traffic AI', icon: Car },
  { id: 'flood', label: 'Flood AI', icon: CloudRain },
  { id: 'pollution', label: 'Air Quality', icon: Wind },
  { id: 'energy', label: 'Smart Energy', icon: Zap },
  { id: 'emergency', label: 'Emergency Sim', icon: Flame },
  { id: 'alerts', label: 'Active Alerts', icon: AlertTriangle },
  { id: 'compare', label: 'Zone Compare', icon: GitCompare },
  { id: 'forecast', label: 'ML Forecaster', icon: TrendingUp },
  { id: 'explain', label: 'Explainable AI', icon: Sparkles },
  { id: 'advisors', label: 'Advisors', icon: Lightbulb },
  { id: 'planning', label: 'Urban Planning', icon: Leaf },
  { id: 'simulation', label: 'Simulation Lab', icon: Sliders },
  { id: 'assistant', label: 'AI Assistant', icon: Bot },
  { id: 'models', label: 'ML Models', icon: Cpu },
  { id: 'db', label: 'SQLite Health', icon: Database },
];

export default function App() {
  const [tab, setTab] = useState('overview');
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [snapshot, setSnapshot] = useState(null);
  const [layer, setLayer] = useState('traffic');
  const [selectedCode, setSelectedCode] = useState('HITEC');
  const [wsConnected, setWsConnected] = useState(false);
  const [authOpen, setAuthOpen] = useState(false);
  const [user, setUser] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    api.snapshot().then(setSnapshot).catch((e) => setError(e.message));
    let ws;
    try {
      ws = new WebSocket(buildWsUrl());
      ws.onopen = () => setWsConnected(true);
      ws.onclose = () => setWsConnected(false);
      ws.onerror = () => setWsConnected(false);
      ws.onmessage = (event) => {
        try {
          const msg = JSON.parse(event.data);
          if (msg.type === 'snapshot' && msg.payload) setSnapshot(msg.payload);
        } catch {
          // ignore malformed frame
        }
      };
    } catch {
      setWsConnected(false);
    }
    return () => ws?.close();
  }, []);

  const zones = snapshot?.zones || [];
  const summary = snapshot?.summary;
  const selectedZone = zones.find((z) => z.code === selectedCode) || zones[0];
  const overall = computeOverallStatus(summary);

  return (
    <div className="min-h-screen flex text-slate-100">
      <aside className={`${sidebarOpen ? 'w-60' : 'w-16'} shrink-0 border-r border-borderline bg-panel/95 transition-all duration-200 flex flex-col`}>
        <div className="p-4 border-b border-borderline flex items-center justify-between gap-2">
          {sidebarOpen && (
            <div>
              <p className="text-sm font-bold tracking-wide text-cyan-300">HYDERABAD DT</p>
              <p className="text-[10px] text-slate-400 uppercase tracking-widest">Smart City Twin</p>
            </div>
          )}
          <button
            onClick={() => setSidebarOpen((o) => !o)}
            className="p-1.5 rounded-lg hover:bg-slate-800 text-slate-300"
            aria-label="Toggle sidebar"
          >
            <Menu className="w-4 h-4" />
          </button>
        </div>

        <nav className="p-2 space-y-1 flex-1 overflow-y-auto">
          {NAV.map((item) => {
            const Icon = item.icon;
            const active = tab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setTab(item.id)}
                className={`w-full flex items-center gap-3 px-3 py-2 rounded-lg text-sm transition ${
                  active
                    ? 'bg-cyan-500/15 text-cyan-300 border border-cyan-500/30'
                    : 'text-slate-400 hover:text-white hover:bg-slate-800/50 border border-transparent'
                }`}
              >
                <Icon className="w-4 h-4 shrink-0" />
                {sidebarOpen && <span className="truncate">{item.label}</span>}
              </button>
            );
          })}
        </nav>
      </aside>

      <div className="flex-1 flex flex-col min-w-0">
        <header className="h-14 border-b border-borderline px-5 flex items-center justify-between bg-obsidian/80 backdrop-blur-md">
          <div className="flex items-center gap-3">
            <h1 className="text-sm md:text-base font-semibold text-white truncate">
              AI-Powered Smart City Control Center
            </h1>
            <DataBadge source="SIMULATED" />
          </div>
          <div className="flex items-center gap-3 text-xs">
            <span className={`px-2 py-0.5 rounded-full border uppercase ${riskBadgeClass(overall)}`}>
              Status: {overall}
            </span>
            <span className="flex items-center gap-1.5 text-slate-400">
              <Activity className={`w-3.5 h-3.5 ${wsConnected ? 'text-emerald-400' : 'text-amber-400'}`} />
              {wsConnected ? 'Live WS' : 'REST Polling'}
            </span>
            <button
              onClick={() => setAuthOpen(true)}
              className="px-2.5 py-1 rounded-lg border border-borderline bg-panel hover:border-cyan-500/40 text-slate-200 flex items-center gap-1.5"
            >
              <Lock className="w-3.5 h-3.5 text-cyan-400" />
              {user ? user.role : 'Sign In'}
            </button>
          </div>
        </header>

        <main className="p-5 flex-1 overflow-y-auto space-y-5">
          {error && (
            <div className="control-panel p-3 text-rose-300 border-rose-500/40 text-sm">
              Backend notice: {error}
            </div>
          )}

          {summary && (tab === 'overview' || tab === 'city3d' || tab === 'osm') && (
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
              <KpiCard label="Avg Congestion" value={summary.avg_congestion} unit="/100" sublabel="City-wide corridors" icon={Car} />
              <KpiCard label="Avg Waterlogging" value={summary.avg_waterlogging_cm} unit="cm" sublabel={`${summary.high_flood_zones} elevated zones`} icon={CloudRain} accent="text-sky-400" />
              <KpiCard label="Air Quality (AQI)" value={summary.avg_aqi} sublabel={`PM2.5 avg ${summary.avg_pm25}`} icon={Wind} accent="text-amber-400" />
              <KpiCard label="Energy Demand" value={summary.total_energy_mw} unit="MW" sublabel={`Solar ${summary.total_solar_mw} MW`} icon={Zap} accent="text-emerald-400" />
            </div>
          )}

          {(tab === 'overview' || tab === 'city3d') && (
            <div className="grid grid-cols-1 xl:grid-cols-3 gap-4">
              <div className="xl:col-span-2 control-panel p-4 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <h2 className="text-sm font-semibold text-white">Interactive 3D Hyderabad Digital Twin</h2>
                  <div className="flex gap-1.5">
                    {['traffic', 'flood', 'pollution', 'energy'].map((l) => (
                      <button
                        key={l}
                        onClick={() => setLayer(l)}
                        className={`px-2.5 py-1 rounded text-xs uppercase border transition ${
                          layer === l
                            ? 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40'
                            : 'text-slate-400 border-borderline hover:text-white'
                        }`}
                      >
                        {l}
                      </button>
                    ))}
                  </div>
                </div>
                <CityTwin3D zones={zones} activeLayer={layer} selectedCode={selectedCode} onSelectZone={setSelectedCode} />
              </div>

              <div className="control-panel p-4 space-y-3">
                <h3 className="text-sm font-semibold text-cyan-300">Selected Zone Inspector</h3>
                {selectedZone ? (
                  <div className="space-y-2 text-sm">
                    <p className="text-lg font-semibold text-white">{selectedZone.name}</p>
                    <p className="text-xs text-slate-400">{selectedZone.category} · Elevation {selectedZone.elevation_m}m · Green {selectedZone.green_cover_pct}%</p>
                    <div className="grid grid-cols-2 gap-2 pt-2 text-xs">
                      <div className="p-2.5 rounded bg-slate-900/70 border border-borderline">
                        <p className="text-slate-400">Congestion</p>
                        <p className="font-mono text-cyan-300 text-base">{selectedZone.traffic.congestion_index}</p>
                      </div>
                      <div className="p-2.5 rounded bg-slate-900/70 border border-borderline">
                        <p className="text-slate-400">Waterlogging</p>
                        <p className="font-mono text-sky-300 text-base">{selectedZone.flood.waterlogging_depth_cm} cm</p>
                      </div>
                      <div className="p-2.5 rounded bg-slate-900/70 border border-borderline">
                        <p className="text-slate-400">AQI</p>
                        <p className="font-mono text-amber-300 text-base">{selectedZone.pollution.aqi}</p>
                      </div>
                      <div className="p-2.5 rounded bg-slate-900/70 border border-borderline">
                        <p className="text-slate-400">Energy</p>
                        <p className="font-mono text-emerald-300 text-base">{selectedZone.energy.demand_mw} MW</p>
                      </div>
                    </div>
                  </div>
                ) : (
                  <p className="text-sm text-slate-400">Loading city zone data...</p>
                )}
              </div>
            </div>
          )}

          {tab === 'osm' && (
            <div className="control-panel p-4 space-y-3">
              <div className="flex items-center justify-between">
                <h2 className="text-sm font-semibold text-white">OpenStreetMap Hyderabad GIS Layer</h2>
                <DataBadge source="SIMULATED" />
              </div>
              <CityMapOSM zones={zones} activeLayer={layer} onSelectZone={setSelectedCode} />
            </div>
          )}

          {['traffic', 'flood', 'pollution', 'energy'].includes(tab) && <DomainView mode={tab} zones={zones} />}
          {tab === 'emergency' && <EmergencyView zones={zones} />}
          {tab === 'alerts' && <AlertsView />}
          {tab === 'compare' && <CompareView zones={zones} />}
          {tab === 'forecast' && <ForecastView zones={zones} />}
          {tab === 'explain' && <ExplainabilityView />}
          {tab === 'advisors' && <AdvisorsView />}
          {tab === 'planning' && <PlanningView />}
          {tab === 'simulation' && <SimulationLab />}
          {tab === 'assistant' && <AssistantView />}
          {tab === 'models' && <ModelsView />}
          {tab === 'db' && <DbDiagnosticsView />}
        </main>
      </div>

      <AuthModal isOpen={authOpen} onClose={() => setAuthOpen(false)} user={user} onAuthChange={setUser} />
    </div>
  );
}
