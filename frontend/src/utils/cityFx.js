/** Pure math helpers for Three.js rain particles, vehicle interpolation, and pulsing rings. */

export function generateRainPositions(count = 100, spread = 80, height = 45) {
  const arr = [];
  for (let i = 0; i < count; i += 1) {
    const s = Math.sin(i * 12.9898) * 43758.5453;
    const t = Math.sin(i * 78.233) * 19341.213;
    const r1 = s - Math.floor(s);
    const r2 = t - Math.floor(t);
    arr.push({
      x: (r1 - 0.5) * spread,
      y: ((i * 7.3) % height) + 2,
      z: (r2 - 0.5) * spread,
    });
  }
  return arr;
}

export function interpolateCorridorPoint(start, end, progress) {
  const t = Math.max(0, Math.min(1, progress));
  const sy = start.y ?? 0.4;
  const ey = end.y ?? 0.4;
  return {
    x: start.x + (end.x - start.x) * t,
    y: sy + (ey - sy) * t,
    z: start.z + (end.z - start.z) * t,
  };
}

export function pulseRingScale(elapsedSeconds, riskLevel) {
  const speed = riskLevel === 'critical' ? 4.2 : riskLevel === 'high' ? 2.6 : 1.2;
  const amp = riskLevel === 'critical' ? 0.35 : riskLevel === 'high' ? 0.22 : 0.08;
  return 1 + Math.sin(elapsedSeconds * speed) * amp;
}
