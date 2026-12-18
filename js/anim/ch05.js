// 5장 실험: 진행파와 기어가기
import { panel, loop, C, label } from '../chapter.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'T', label: '한 걸음 시간 (초)', min: 0.4, max: 3, step: 0.05, value: 1.2, dp: 2 },
    { key: 'stride', label: '보폭', min: 0, max: 0.8, step: 0.01, value: 0.25, dp: 2 },
    { key: 'A', label: '물결 높이 A', min: 0, max: 0.2, step: 0.005, value: 0.06, dp: 3 },
  ], toggles: [{ key: 'rev', label: '물결 방향 거꾸로 (빼기 → 더하기)', value: false }] });
  const g = p.g; let x = 0, ph = 0;
  p.st.onReset = () => { x = 0; ph = 0; };
  loop(p, dt => {
    ph = (ph + dt / p.val.T) % 1;
    x += (p.val.stride / p.val.T) * (1 - Math.cos(2 * Math.PI * ph)) * dt;
  }, () => {
    const t = p.st.t, W = 2 * Math.PI / p.val.T, K = 3, sgn = p.val.rev ? 1 : -1;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    // 위: 기어가는 슬라임 (옆모습)
    const by = 200, S = 110, span = 760 / S, cx = 60 + ((x % span) + span) % span * S;
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(20, by); g.lineTo(860, by); g.stroke();
    g.beginPath();
    for (let k = 0; k <= 80; k++) {
      const s = -1.15 + 2.3 * k / 80, top = Math.sqrt(Math.max(0, 1 - (s / 1.15) ** 2)) * 0.9;
      const w = 1 + p.val.A * Math.sin(K * s + sgn * W * t);
      const X = cx + s * S * 0.6, Y = by - top * w * S * 0.8;
      k ? g.lineTo(X, Y) : g.moveTo(X, Y);
    }
    g.closePath(); g.fillStyle = 'rgba(123,224,196,.2)'; g.fill(); g.strokeStyle = C.green; g.lineWidth = 2.5; g.stroke(); g.lineWidth = 1;
    g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + 0.45 * S, by - 0.5 * S, 4, 0, 7); g.fill();
    label(g, '→ 앞', cx + 0.75 * S, by - 8, C.sub, 12);
    // 아래: 물결 그래프
    const gy = 320, gw = 760, gx = 60;
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(gx, gy); g.lineTo(gx + gw, gy); g.stroke();
    g.strokeStyle = C.amber; g.lineWidth = 2; g.beginPath();
    for (let k = 0; k <= 200; k++) { const s = -1.15 + 2.3 * k / 200, X = gx + gw * k / 200, Y = gy - Math.sin(K * s + sgn * W * t) * 60; k ? g.lineTo(X, Y) : g.moveTo(X, Y); }
    g.stroke(); g.lineWidth = 1;
    const crest = ((Math.PI / 2 - sgn * W * t) / K % (2 * Math.PI / K) + 2 * Math.PI / K) % (2 * Math.PI / K) - 1.15;
    for (let c = crest; c < 1.15; c += 2 * Math.PI / K) if (c > -1.15) { g.fillStyle = C.coral; g.beginPath(); g.arc(gx + gw * (c + 1.15) / 2.3, gy - 60, 6, 0, 7); g.fill(); }
    label(g, `sin(3 × s ${p.val.rev ? '+' : '−'} ω × t): 분홍 = 물결 꼭대기 (${p.val.rev ? '뒤로' : '앞으로'} 흐름)`, gx, gy - 80, C.text, 13);
    label(g, '← 뒤 · 몸 위 자리 s · 앞 →', gx + gw / 2 - 90, gy + 85, C.sub, 12);
    p.read.textContent = `ω = 2π ÷ ${p.val.T.toFixed(2)} = ${W.toFixed(3)}  ·  물결 빠르기 ω ÷ k = ${(W / K).toFixed(3)} (${p.val.rev ? '뒤로' : '앞으로'})\n`
      + `기어가는 속도 = ${p.val.stride.toFixed(2)} ÷ ${p.val.T.toFixed(2)} = ${(p.val.stride / p.val.T).toFixed(3)}  ·  지금까지 간 거리 ${x.toFixed(2)}`;
  });
}
