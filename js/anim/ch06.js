// 6장 실험: 메타볼 — 기운을 더해 1 이상이면 몸
import { panel, loop, C, label } from '../chapter.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'd', label: '두 슬라임 사이 거리 d (멈춘 뒤 움직여 보세요)', min: 1.6, max: 4.5, step: 0.01, value: 3.0, dp: 2 },
    { key: 'iso', label: '겉면 기준값', min: 0.5, max: 1.5, step: 0.05, value: 1, dp: 2 },
  ], toggles: [{ key: 'sum', label: '기운 더하기 (끄면 큰 쪽만)', value: true }] });
  const g = p.g, N = 4, img = g.createImageData(880 / N | 0, 420 / N | 0);
  loop(p, () => {}, () => {
    const d = p.st.running ? 2.9 + 1.2 * Math.cos(p.st.t * 0.5) : p.val.d, iso = p.val.iso, S = 70, cx = 440, cy = 200;
    const W = img.width, H = img.height;
    for (let yy = 0; yy < H; yy++) for (let xx = 0; xx < W; xx++) {
      const x = (xx * N - cx) / S, y = (yy * N - cy) / S;
      const f1 = 1 / ((x + d / 2) ** 2 + y * y + 1e-6), f2 = 1 / ((x - d / 2) ** 2 + y * y + 1e-6);
      const f = p.val.sum ? f1 + f2 : Math.max(f1, f2), k = (yy * W + xx) * 4;
      const inside = f >= iso, edge = Math.abs(f - iso) < 0.04 * iso;
      img.data[k] = edge ? 255 : inside ? 40 : 11; img.data[k + 1] = edge ? 255 : inside ? 120 + Math.min(80, f * 25) : 31 + Math.min(40, f * 30); img.data[k + 2] = edge ? 255 : inside ? 105 : 32; img.data[k + 3] = 255;
    }
    g.putImageData(img, 0, 0); g.drawImage(g.canvas, 0, 0, W, H, 0, 0, 880, 420);
    g.fillStyle = C.coral; for (const s of [-1, 1]) { g.beginPath(); g.arc(cx + s * d / 2 * S, cy, 5, 0, 7); g.fill(); }
    g.fillStyle = C.amber; g.beginPath(); g.arc(cx, cy, 5, 0, 7); g.fill();
    const mid = p.val.sum ? 8 / (d * d) : 4 / (d * d);
    label(g, `가운데 기운 ${mid.toFixed(3)} ${mid >= iso ? '≥' : '<'} ${iso.toFixed(2)} → ${mid >= iso ? '이어짐' : '떨어져 있음'}`, 30, 395, mid >= iso ? C.green : C.amber, 15);
    label(g, '밝을수록 기운이 셈 · 흰 선 = 겉면(기운 = 기준값) · 분홍 = 슬라임 중심 · 주황 = 한가운데', 30, 30, C.text, 13);
    p.read.textContent = `거리 ${d.toFixed(2)}: 한가운데까지 ${(d / 2).toFixed(3)} → 한 슬라임 기운 1 ÷ ${(d / 2).toFixed(3)}² = ${(4 / d / d).toFixed(3)}${p.val.sum ? `, 둘을 더하면 ${(8 / d / d).toFixed(3)}` : ' (큰 쪽만)'}\n`
      + `이어지는 거리 = √(${p.val.sum ? 8 : 4} ÷ ${iso.toFixed(2)}) = ${Math.sqrt((p.val.sum ? 8 : 4) / iso).toFixed(3)}`;
  });
}
