const API_BASE = import.meta.env.VITE_API_BASE || '/api/v1';

export function buildWsUrl() {
  const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
  return `${protocol}//${window.location.host}/ws/telemetry`;
}

export async function apiRequest(path, options = {}) {
  const token = localStorage.getItem('hyd_dt_token');
  const headers = {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...(options.headers || {}),
  };

  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
  });
  if (!response.ok) {
    let detail = `Request failed (${response.status})`;
    try {
      const err = await response.json();
      detail = err.detail || detail;
    } catch {
      // ignore json parse error
    }
    throw new Error(detail);
  }
  return response.json();
}

export const api = {
  health: () => apiRequest('/health'),
  snapshot: () => apiRequest('/snapshot'),
  zones: () => apiRequest('/zones'),
  traffic: (zone) => apiRequest(`/traffic${zone ? `?zone_code=${zone}` : ''}`),
  flood: (zone) => apiRequest(`/flood${zone ? `?zone_code=${zone}` : ''}`),
  pollution: (zone) => apiRequest(`/pollution${zone ? `?zone_code=${zone}` : ''}`),
  energy: (zone) => apiRequest(`/energy${zone ? `?zone_code=${zone}` : ''}`),
  incidents: () => apiRequest('/emergency/incidents'),
  createIncident: (payload) =>
    apiRequest('/emergency/incidents', { method: 'POST', body: JSON.stringify(payload) }),
  calculateRoute: (payload) =>
    apiRequest('/emergency/route', { method: 'POST', body: JSON.stringify(payload) }),
  modelsStatus: () => apiRequest('/models/status'),
  forecast: (payload) =>
    apiRequest('/predictions/forecast', { method: 'POST', body: JSON.stringify(payload) }),
  runSimulation: (payload) =>
    apiRequest('/simulations/run', { method: 'POST', body: JSON.stringify(payload) }),
  simulationHistory: () => apiRequest('/simulations/history'),
  askAssistant: (question) =>
    apiRequest('/assistant/query', { method: 'POST', body: JSON.stringify({ question }) }),
  login: (email, password) =>
    apiRequest('/auth/login', { method: 'POST', body: JSON.stringify({ email, password }) }),
};
