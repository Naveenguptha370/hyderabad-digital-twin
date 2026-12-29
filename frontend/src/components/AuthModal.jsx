import React, { useState } from 'react';
import { Lock, LogOut, X } from 'lucide-react';
import { api } from '../services/api';

/** Authentication modal for JWT login and role-based session switching. */
export function AuthModal({ isOpen, onClose, user, onAuthChange }) {
  const [email, setEmail] = useState('analyst@hyderabaddt.local');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  if (!isOpen) return null;

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      const res = await api.login(email, password);
      localStorage.setItem('hyd_dt_token', res.access_token);
      onAuthChange?.(res.user);
      onClose?.();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('hyd_dt_token');
    onAuthChange?.(null);
    onClose?.();
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4">
      <div className="control-panel w-full max-w-md p-5 space-y-4">
        <div className="flex items-center justify-between">
          <h3 className="text-base font-semibold text-white flex items-center gap-2">
            <Lock className="w-4 h-4 text-cyan-400" />
            Operator Sign In
          </h3>
          <button onClick={onClose} className="text-slate-400 hover:text-white" aria-label="Close">
            <X className="w-4 h-4" />
          </button>
        </div>

        {user ? (
          <div className="space-y-3 text-sm">
            <p className="text-slate-300">Signed in as <strong className="text-white">{user.email}</strong> ({user.role})</p>
            <button
              onClick={handleLogout}
              className="w-full py-2 rounded-lg bg-rose-500/20 border border-rose-500/40 text-rose-200 flex items-center justify-center gap-2"
            >
              <LogOut className="w-4 h-4" /> Sign Out
            </button>
          </div>
        ) : (
          <form onSubmit={handleLogin} className="space-y-3">
            {error && <p className="text-xs text-rose-300">{error}</p>}
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="Email"
              required
              className="w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
            />
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Password"
              required
              className="w-full bg-slate-900 border border-borderline rounded-lg px-3 py-2 text-sm text-white"
            />
            <button
              type="submit"
              disabled={loading}
              className="w-full py-2 rounded-lg bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-semibold text-sm"
            >
              {loading ? 'Signing in...' : 'Sign In'}
            </button>
          </form>
        )}
      </div>
    </div>
  );
}
