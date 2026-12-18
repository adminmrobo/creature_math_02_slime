// 3장 실험: 눌러도 부피 지키기
import { panel, loop, C, label } from '../chapter.js';
import { keepVolume } from '../slime-core.js';
import { blob } from './ch02.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'sy', label: '가장 눌린 키 배율', min: 0.35, max: 1.8, step: 0.01, value: 0.64, dp: 2 },
  ], toggles: [{ key: 'on', label: '부피 지키기 켜기', value: true }] });
  const g = p.g;
  loop(p, () => {}, () => {
    const sy = p.st.running ? p.val.sy + (1 - p.val.sy) * (0.5 + 0.5 * Math.cos(p.st.t * 1.6)) : p.val.sy;   // 움직이는 중: 1과 고른 키 사이를 오감
    const [a, b] = keepVolume(sy, 1, p.val.on ? 1 : 0), vol = a * b * sy;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const by = 330; g.strokeStyle = C.grid; g.beginPath(); g.moveTo(30, by); g.lineTo(560, by); g.stroke();
    g.setLineDash([5, 5]); blob(g, 290, by, 150, 150, 'rgba(255,255,255,.35)', 'rgba(0,0,0,0)'); g.setLineDash([]);
    blob(g, 290, by, 150 * a, 150 * sy, p.val.on ? C.green : C.coral, p.val.on ? 'rgba(123,224,196,.2)' : 'rgba(255,122,156,.18)');
    label(g, '점선 = 보통 모양', 40, 40, C.sub, 13);
    // 부피 막대
    const bx = 640, bh = 260, base = 350;
    g.strokeStyle = C.grid; g.strokeRect(bx, base - bh, 60, bh);
    g.fillStyle = Math.abs(vol - 1) < 0.01 ? C.green : C.coral; g.fillRect(bx, base - bh * Math.min(vol, 1.6) / 1.6, 60, bh * Math.min(vol, 1.6) / 1.6);
    g.strokeStyle = C.white; g.beginPath(); g.moveTo(bx - 8, base - bh / 1.6); g.lineTo(bx + 68, base - bh / 1.6); g.stroke();
    label(g, '부피', bx + 14, base + 22, C.text, 14); label(g, '1', bx + 74, base - bh / 1.6 + 5, C.white, 13);
    label(g, vol.toFixed(3), bx + 6, base - bh - 10, C.text, 15);
    p.read.textContent = `키 ${sy.toFixed(3)} → 옆 배율 ${p.val.on ? `1 ÷ √${sy.toFixed(3)} = ` : '(지키기 꺼짐) '}${a.toFixed(3)}\n`
      + `부피 = ${a.toFixed(3)} × ${b.toFixed(3)} × ${sy.toFixed(3)} = ${vol.toFixed(3)}${Math.abs(vol - 1) < 0.01 ? '  ✓ 그대로' : `  ← 젤리 ${Math.abs(100 * (1 - vol)).toFixed(0)}% ${vol < 1 ? '사라짐' : '늘어남'}`}`;
  });
}
