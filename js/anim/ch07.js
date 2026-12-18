// 7장 실험: 이분법으로 겉면 찾기
import { panel, loop, C, label } from '../chapter.js';
import { bisect } from '../slime-core.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'steps', label: '반복 횟수', min: 0, max: 12, step: 1, value: 8, dp: 0 },
    { key: 'D', label: '이웃까지 거리', min: 2.6, max: 4.5, step: 0.05, value: 3.2, dp: 2 },
  ] });
  const g = p.g;
  loop(p, () => {}, () => {
    const D = p.val.D, n = p.val.steps;
    const f = r => 1 / (r * r) + 1 / ((D - r) ** 2);
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    // 왼쪽: 수직선 위 구간
    const x0 = 40, x1 = 420, L = 0.5, H = 1.6, X = r => x0 + (r - L) / (H - L) * (x1 - x0);
    let lo = L, hi = H; const show = p.st.running ? Math.floor(p.st.t * 1.5) % (n + 2) : n;
    label(g, '구간 [0.5, 1.6]을 매번 절반으로', x0, 30, C.text, 13);
    for (let k = 0; k <= Math.min(show, n); k++) {
      const y = 56 + k * 26;
      g.fillStyle = 'rgba(123,224,196,.7)'; g.fillRect(X(lo), y, Math.max(2, X(hi) - X(lo)), 10);
      if (k < n && k < show) { const m = (lo + hi) / 2, inside = f(m) >= 1; g.fillStyle = inside ? C.green : C.coral; g.beginPath(); g.arc(X(m), y + 5, 4, 0, 7); g.fill(); if (inside) lo = m; else hi = m; }
      label(g, `${k}`, x0 - 22, y + 10, C.sub, 11);
    }
    // 오른쪽: 두 슬라임, 중심에서 여러 방향으로 겉면 찾기
    const cx = 520, cy = 230, S = 75;
    g.strokeStyle = 'rgba(255,255,255,.15)'; g.beginPath(); g.arc(cx + D * S, cy, S, 0, 7); g.stroke();
    g.beginPath();
    for (let a = 0; a <= 120; a++) {
      const th = 2 * Math.PI * a / 120, ux = Math.cos(th), uy = Math.sin(th);
      const F = r => 1 / (r * r) + 1 / ((r * ux - D) ** 2 + (r * uy) ** 2);
      const r = n === 0 ? 1.35 : bisect(F, 0.5, 2.2, n);
      const Xp = cx + ux * r * S, Yp = cy - uy * r * S; a ? g.lineTo(Xp, Yp) : g.moveTo(Xp, Yp);
    }
    g.closePath(); g.fillStyle = 'rgba(123,224,196,.18)'; g.fill(); g.strokeStyle = C.green; g.lineWidth = 2; g.stroke(); g.lineWidth = 1;
    g.fillStyle = C.coral; g.beginPath(); g.arc(cx, cy, 4, 0, 7); g.arc(cx + D * S, cy, 4, 0, 7); g.fill();
    label(g, '왼쪽 슬라임 겉면: 방향 120개마다 이분법', cx - 90, 30, C.text, 13);
    const r = bisect(f, 0.5, 1.6, n);
    p.read.textContent = `${n}번 반복: 남은 구간 1.1 ÷ 2^${n} = ${(1.1 / 2 ** n).toFixed(4)}  ·  이웃 쪽 겉면 r = ${r.toFixed(4)}, f(r) = ${f(r).toFixed(4)}\n`
      + `이웃이 없을 때(1)보다 ${((r - 1) * 100).toFixed(1)}% 부풀었음  ·  점 2,304개 × ${n}번 = ${(2304 * n).toLocaleString()}번 계산`;
  });
}
