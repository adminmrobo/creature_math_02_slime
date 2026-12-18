// 4장 실험: 중력과 반발 계수
import { panel, loop, C, label } from '../chapter.js';
import { springStep } from '../slime-core.js';
import { blob } from './ch02.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'e', label: '반발 계수 e', min: 0, max: 0.95, step: 0.05, value: 0.6, dp: 2 },
    { key: 'g', label: '중력 g (1.6 달 · 9.8 지구)', min: 1.6, max: 25, step: 0.1, value: 9.8, dp: 1 },
    { key: 'hop', label: '뛰는 속도', min: 1, max: 7, step: 0.1, value: 4.4, dp: 1 },
  ] });
  const g = p.g; let y = 0, v = 0, sy = 1, sv = 0, peak = 0, wait = 0.5; let peaks = [];
  const start = () => { y = 0; v = p.val.hop; peaks = []; peak = 0; };
  p.st.onReset = () => { y = 0; v = 0; wait = 0.3; peaks = []; };
  loop(p, dt => {
    [sy, sv] = springStep(sy, sv, 120, 4, dt);
    if (wait > 0) { wait -= dt; if (wait <= 0) { start(); sv += 2.5; } return; }
    v -= p.val.g * dt; y += v * dt; peak = Math.max(peak, y);
    if (y < 0) {
      y = 0;
      if (v < -0.6) { peaks.push(peak); peak = 0; sv += v * 0.9; v = -p.val.e * v; }
      else { v = 0; if (peak > 0.01) peaks.push(peak); peak = 0; wait = 1.2; }
    }
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const by = 370, S = 140; sy = Math.max(0.35, Math.min(1.8, sy));
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(30, by); g.lineTo(420, by); g.stroke();
    for (let k = 1; k <= 2; k++) { g.strokeStyle = 'rgba(255,255,255,.06)'; g.beginPath(); g.moveTo(30, by - k * S); g.lineTo(420, by - k * S); g.stroke(); label(g, `높이 ${k}`, 34, by - k * S - 4, C.sub, 11); }
    blob(g, 225, by - y * S, 60 / Math.sqrt(sy), 70 * sy);
    // 오른쪽: 튈 때마다 높이 막대
    const gx = 470, gw = 380;
    g.strokeStyle = C.grid; g.strokeRect(gx, by - 2.2 * S + 20, gw, 2.2 * S - 20);
    const pk = [...peaks, ...(wait > 0 ? [] : [peak])].slice(0, 8);
    pk.forEach((h, k) => { const bw = 36, X = gx + 16 + k * 45; g.fillStyle = k < peaks.length ? C.amber : 'rgba(242,177,85,.4)'; g.fillRect(X, by - h * S, bw, h * S); label(g, h.toFixed(3), X, by - h * S - 6, C.text, 11); });
    label(g, '튈 때마다 최고 높이 (막대)', gx, by - 2.2 * S + 12, C.text, 13);
    const h0 = p.val.hop ** 2 / (2 * p.val.g);
    p.read.textContent = `최고 높이 = ${p.val.hop.toFixed(1)}² ÷ (2 × ${p.val.g.toFixed(1)}) = ${h0.toFixed(3)}  ·  튈 때마다 × ${p.val.e.toFixed(2)}² = × ${(p.val.e ** 2).toFixed(3)}\n`
      + `첫 비행 ${(2 * p.val.hop / p.val.g).toFixed(3)}초, 모든 튀기 끝날 때까지 ${p.val.e < 1 ? (2 * p.val.hop / p.val.g / (1 - p.val.e)).toFixed(2) + '초' : '끝나지 않음'}  ·  지금 높이 ${y.toFixed(3)}`;
  });
}
