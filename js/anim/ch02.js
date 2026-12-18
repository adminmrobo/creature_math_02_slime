// 2장 실험: 감쇠 용수철 — 꾹 눌렀다 놓기
import { panel, loop, C, label } from '../chapter.js';
import { springStep } from '../slime-core.js';
export function blob(g, cx, by, w, h, col = C.green, fill = 'rgba(123,224,196,.18)') {   // 바닥 by 위에 폭 w, 키 h인 젤리
  g.beginPath(); g.moveTo(cx - w, by);
  g.bezierCurveTo(cx - w, by - h * 0.75, cx - w * 0.55, by - h, cx, by - h);
  g.bezierCurveTo(cx + w * 0.55, by - h, cx + w, by - h * 0.75, cx + w, by);
  g.closePath(); g.fillStyle = fill; g.fill(); g.strokeStyle = col; g.lineWidth = 2.5; g.stroke(); g.lineWidth = 1;
  g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + w * 0.35, by - h * 0.55, 4, 0, 7); g.arc(cx + w * 0.6, by - h * 0.55, 4, 0, 7); g.fill();
}
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'k', label: '용수철 세기 k', min: 10, max: 400, step: 5, value: 120, dp: 0 },
    { key: 'c', label: '출렁임 깎기 c', min: 0, max: 30, step: 0.5, value: 4, dp: 1 },
  ] });
  const g = p.g; let sy = 0.7, sv = 0, since = 0; const hist = [];
  const poke = document.createElement('button'); poke.className = 'btn'; poke.textContent = '꾹 누르기 (키 0.7)';
  poke.onclick = () => { sy = 0.7; sv = 0; since = 0; }; root.querySelector('.bar').prepend(poke);
  p.st.onReset = () => { sy = 0.7; sv = 0; since = 0; hist.length = 0; };
  loop(p, dt => {
    [sy, sv] = springStep(sy, sv, p.val.k, p.val.c, dt); sy = Math.max(0.3, Math.min(1.8, sy));
    since += dt; if (since > 5 && p.val.c > 0) { sy = 0.7; sv = 0; since = 0; }
    hist.push(sy); if (hist.length > 180) hist.shift();
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const by = 330; g.strokeStyle = C.grid; g.beginPath(); g.moveTo(30, by); g.lineTo(330, by); g.stroke();
    g.setLineDash([5, 5]); g.strokeStyle = 'rgba(255,255,255,.3)'; g.beginPath(); g.moveTo(40, by - 160); g.lineTo(320, by - 160); g.stroke(); g.setLineDash([]);
    blob(g, 180, by, 120 / Math.sqrt(sy), 160 * sy);
    label(g, '점선 = 보통 키(1)', 40, by - 168, C.sub, 12);
    const gx = 380, gy = 340, gw = 470, gh = 280;
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    const y1 = gy - gh / 2; g.beginPath(); g.moveTo(gx, y1); g.lineTo(gx + gw, y1); g.stroke();
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath();
    hist.forEach((v, n) => { const X = gx + gw * n / 180, Y = y1 - (v - 1) * 300; n ? g.lineTo(X, Y) : g.moveTo(X, Y); }); g.stroke(); g.lineWidth = 1;
    label(g, '키 배율 (최근 6초) — 가운데 선이 1', gx, gy - gh - 10, C.text, 13);
    const a = -p.val.k * (sy - 1) - p.val.c * sv;
    p.read.textContent = `지금 키 ${sy.toFixed(3)}, 속도 ${sv.toFixed(3)}  ·  가속도 = −${p.val.k} × (${sy.toFixed(3)} − 1) − ${p.val.c} × ${sv.toFixed(3)} = ${a.toFixed(2)}\n`
      + `한 번 떨리는 시간 = 2π ÷ √${p.val.k} = ${(2 * Math.PI / Math.sqrt(p.val.k)).toFixed(3)}초  ·  1초 뒤 남는 폭 = e^(−${p.val.c} ÷ 2) = ${Math.exp(-p.val.c / 2).toFixed(3)}`;
  });
}
