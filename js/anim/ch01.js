// 1장 실험: 두 각도로 점 자리 정하기
import { panel, loop, C, label } from '../chapter.js';
import { dirPoint, SHAPE } from '../slime-core.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'rings', label: '위에서 아래 줄 수', min: 2, max: 32, step: 1, value: 24, dp: 0 },
    { key: 'i', label: '짚어 볼 줄 (위에서 몇 번째)', min: 1, max: 32, step: 1, value: 6, dp: 0 },
    { key: 'j', label: '짚어 볼 자리 (둘레 몇 번째, 96개 중)', min: 0, max: 95, step: 1, value: 24, dp: 0 },
  ] });
  const g = p.g, AR = 96, o = [0, 0, 0];
  loop(p, () => {}, () => {
    const R = p.val.rings, i = Math.min(p.val.i, R), j = p.val.j, t = p.st.t;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    // 왼쪽: 옆에서 본 모습 (천천히 돌아감)
    const cx = 230, cy = 290, S = 150, rot = t * 0.4;
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(40, cy + 2); g.lineTo(420, cy + 2); g.stroke();
    for (let a = 1; a <= R; a++) for (let b = 0; b < AR; b += 2) {
      dirPoint(a, b, R, AR, o);
      const x = o[0] * Math.cos(rot) - o[2] * Math.sin(rot), z = o[0] * Math.sin(rot) + o[2] * Math.cos(rot);
      const y = o[1] * (o[1] > 0 ? SHAPE.top : SHAPE.base);
      const X = cx + x * SHAPE.wide * S, Y = cy - (y + SHAPE.base) * S * 0.9;
      const hit = a === i;
      g.fillStyle = hit ? C.amber : `rgba(123,224,196,${0.25 + 0.45 * (z + 1) / 2})`;
      g.fillRect(X - 1.5, Y - 1.5, hit ? 4 : 3, hit ? 4 : 3);
    }
    label(g, '옆에서 본 모습: 주황 = 짚은 줄', 40, 30, C.text, 14);
    // 오른쪽: 위에서 본 모습
    const tx = 660, ty = 210, TS = 150;
    g.strokeStyle = C.grid; g.beginPath(); g.arc(tx, ty, TS * SHAPE.wide * 0.85, 0, 7); g.stroke();
    for (let b = 0; b < AR; b++) {
      dirPoint(i, b, R, AR, o);
      const X = tx + o[0] * TS * 0.85 * SHAPE.wide, Y = ty - o[2] * TS * 0.85 * SHAPE.wide;
      g.fillStyle = b === j ? C.coral : C.amber; g.beginPath(); g.arc(X, Y, b === j ? 7 : 2.5, 0, 7); g.fill();
    }
    const ph = 2 * Math.PI * j / AR;
    g.strokeStyle = C.coral; g.beginPath(); g.moveTo(tx, ty); g.lineTo(tx + Math.cos(ph) * 60, ty - Math.sin(ph) * 60); g.stroke();
    label(g, '위에서 본 짚은 줄: 분홍 = 짚은 자리 (φ)', 500, 30, C.text, 14);
    dirPoint(i, j, R, AR, o);
    const th = Math.PI * i / (R + 1);
    label(g, `점 ${R} × 96 = ${(R * 96).toLocaleString()}개`, 40, 400, C.green, 15);
    p.read.textContent = `θ = 180° × ${i} ÷ ${R + 1} = ${(180 * i / (R + 1)).toFixed(1)}°,  φ = 360° × ${j} ÷ 96 = ${(360 * j / 96).toFixed(1)}°\n`
      + `방향 (x, y, z) = (${o[0].toFixed(3)}, ${o[1].toFixed(3)}, ${o[2].toFixed(3)})  →  슬라임 모양 입히면 (${(o[0] * SHAPE.wide).toFixed(3)}, ${(o[1] * (o[1] > 0 ? SHAPE.top : SHAPE.base)).toFixed(3)}, ${(o[2] * SHAPE.wide).toFixed(3)})`;
    void th;
  });
}
