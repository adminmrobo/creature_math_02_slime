# -*- coding: utf-8 -*-
"""첫 화면 목차 카드: 장마다 작은 인포그래픽(SVG)과 그 장에 나오는 식구 얼굴."""
import math

G = '#5eead4'; D = '#2dd4bf'; W = '#e6fffa'; P = '#f472b6'; Y = '#fbbf24'

def _dome(cx, base, rx, ry, rings=5, dots=True, col=G):
    s = f'<path d="M{cx-rx},{base} A{rx},{ry} 0 0 1 {cx+rx},{base} Z" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-width="1.6"/>'
    if dots:
        for i in range(1, rings):
            y = base - ry * i / rings; w = rx * math.sqrt(1 - (i / rings) ** 2)
            s += f'<ellipse cx="{cx}" cy="{y:.1f}" rx="{w:.1f}" ry="{w*0.16:.1f}" fill="none" stroke="{col}" stroke-width="1.1" stroke-dasharray="1.2 2.6" stroke-linecap="round"/>'
    return s

def _txt(x, y, t, col=W, size=12, anchor='middle'):
    return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-family="DejaVu Sans Mono,monospace" text-anchor="{anchor}" font-weight="700">{t}</text>'

def svg(n):
    if n == 1:
        b = _dome(62, 74, 44, 50, 6) + f'<path d="M62,24 Q78,50 74,74" fill="none" stroke="{Y}" stroke-width="1.3" stroke-dasharray="2 2.4"/>'
        b += f'<circle cx="77.5" cy="49" r="3.4" fill="{P}"/>' + _txt(128, 44, '24줄', size=15) + _txt(128, 64, '×96', size=15)
    elif n == 2:
        pts = ' '.join(f'{12+i*1.4:.1f},{48-30*math.exp(-i/34)*math.cos(i/6.2):.1f}' for i in range(100))
        b = f'<line x1="10" y1="48" x2="152" y2="48" stroke="{W}" stroke-opacity=".25"/><polyline points="{pts}" fill="none" stroke="{G}" stroke-width="2"/>'
        b += _txt(118, 20, 'k 120 · c 4', size=13)
    elif n == 3:
        b = _dome(38, 74, 22, 46, 5) + _dome(112, 74, 40, 26, 4)
        b += f'<path d="M64,52 L80,52" stroke="{Y}" stroke-width="2" marker-end="url(#ar)"/>' + _txt(100, 18, '키 × 옆² = 1', size=13)
    elif n == 4:
        b = f'<line x1="8" y1="78" x2="154" y2="78" stroke="{W}" stroke-opacity=".35"/>'
        x, h = 14, 62
        for i in range(4):
            w = 46 * math.sqrt(h / 62)
            b += f'<path d="M{x:.1f},78 Q{x+w/2:.1f},{78-2*h:.1f} {x+w:.1f},78" fill="none" stroke="{G}" stroke-width="1.8" stroke-dasharray="3 3"/>'
            x += w; h *= 0.36
        b += f'<circle cx="37" cy="17" r="6" fill="{G}" fill-opacity=".5" stroke="{G}"/>' + _txt(122, 30, '×0.36', size=15)
    elif n == 5:
        pts = ' '.join(f'{8+i*1.5:.1f},{62-9*math.sin(i/7):.1f}' for i in range(98))
        b = _dome(80, 52, 40, 32, 4) + f'<polyline points="{pts}" fill="none" stroke="{Y}" stroke-width="2"/>'
        b += f'<path d="M120,14 L150,14" stroke="{P}" stroke-width="2.2" marker-end="url(#arp)"/>' + _txt(40, 86, 'sin(kx−ωt)', size=12)
    elif n == 6:
        b = (f'<path d="M30,50 C30,22 64,22 72,40 C78,46 84,46 90,40 C98,22 132,22 132,50 C132,78 98,78 90,60 C84,54 78,54 72,60 C64,78 30,78 30,50 Z" fill="{G}" fill-opacity=".18" stroke="{G}" stroke-width="1.8"/>'
             f'<circle cx="51" cy="50" r="3" fill="{P}"/><circle cx="111" cy="50" r="3" fill="{P}"/>'
             f'<line x1="51" y1="84" x2="111" y2="84" stroke="{Y}" stroke-width="1.4"/>') + _txt(104, 16, '2.83R 안이면 합체', size=12)
    else:
        b = ''
        for i in range(5):
            w = 132 / 2 ** i; x = 14 + (132 - w) * (0.62 if i else 0)
            x = min(x, 146 - w)
            b += f'<rect x="{x:.1f}" y="{14+i*13}" width="{max(w,2):.1f}" height="8" rx="3" fill="{G}" fill-opacity="{0.35+0.13*i:.2f}"/>'
        b += f'<line x1="97" y1="10" x2="97" y2="80" stroke="{P}" stroke-width="1.5" stroke-dasharray="3 3"/>' + _txt(10, 86, '8번 → 1/256', size=12, anchor='start')
    defs = (f'<defs><marker id="ar" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{Y}"/></marker>'
            f'<marker id="arp" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{P}"/></marker></defs>')
    return f'<svg viewBox="0 0 160 90" role="img" aria-hidden="true">{defs}{b}</svg>'

HOOK = {
    1: '점 2,304개를 위도·경도처럼 줄 세워 둥근 몸을 만듭니다.',
    2: '되미는 힘과 깎는 힘 두 개로 0.6초 만에 출렁임이 멈춥니다.',
    3: '키가 줄면 옆으로 퍼져 젤리 양이 그대로입니다.',
    4: '튈 때마다 높이가 0.36배, 2.2초 뒤면 바닥에 멈춥니다.',
    5: '몸에 물결을 흘려 보내 1초에 0.2씩 앞으로 갑니다.',
    6: '둘의 기운을 더해 2.83R 안으로 오면 한 몸이 됩니다.',
    7: '구간을 8번 반으로 잘라 겉면 자리를 1/256까지 좁힙니다.',
}

def cards(chapters, cast, E):
    out = []
    for c in chapters:
        n = c['num']; who = [w for w in dict.fromkeys(m[0] for m in c['open_talk'])]
        faces = ''.join(f'<img src="{cast[w][1]}" alt="{cast[w][0]}" title="{cast[w][0]}" width="34" height="34" loading="lazy">' for w in who)
        names = '·'.join(cast[w][0] for w in who)
        title = c['title'].split(' — ')[0]
        out.append(f'''<a class="tc" href="{c["slug"]}.html">
  <div class="tc-art"><span class="tc-n">{n}장</span>{svg(n)}<span class="tc-faces" aria-label="나오는 식구: {E(names)}">{faces}</span></div>
  <div class="tc-body"><span class="tc-chip">{E(c["kg"][0][0])}</span><b>{E(title)}</b><p>{E(HOOK[n])}</p></div>
</a>''')
    return '\n'.join(out)

CSS = '''
  .toc-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(230px,1fr)); gap:14px; margin:8px 0 14px; }
  .tc { display:flex; flex-direction:column; border:1px solid var(--line); border-radius:14px; overflow:hidden; text-decoration:none; color:inherit; background:#fff; transition:transform .15s, box-shadow .15s; }
  .tc:hover { transform:translateY(-2px); box-shadow:0 8px 22px rgba(10,40,40,.14); }
  .tc-art { position:relative; background:linear-gradient(160deg,#0f3a3a,#082022); padding:10px 12px 6px; }
  .tc-art svg { display:block; width:100%; height:auto; }
  .tc-n { position:absolute; left:10px; top:8px; font-size:12px; font-weight:700; color:#082022; background:#5eead4; border-radius:20px; padding:2px 9px; }
  .tc-faces { position:absolute; right:8px; bottom:-14px; display:flex; }
  .tc-faces img { width:34px; height:34px; border-radius:50%; border:2px solid #fff; background:#f4f7f9; margin-left:-8px; }
  .tc-body { padding:16px 14px 14px; }
  .tc-chip { display:inline-block; font-size:12px; color:#0f766e; background:#e6fffa; border-radius:20px; padding:1px 9px; margin-bottom:6px; }
  .tc-body b { display:block; font-size:16px; line-height:1.35; }
  .tc-body p { margin:6px 0 0; font-size:13.5px; line-height:1.55; color:var(--sub); }
  @media (max-width:640px){
    .toc-grid { grid-template-columns:1fr; gap:10px; }
    .tc { flex-direction:row; }
    .tc-art { width:48%; flex:none; padding:22px 8px 18px; display:flex; align-items:center; }
    .tc-faces { right:6px; bottom:4px; }
    .tc-faces img { width:28px; height:28px; }
    .tc-body { padding:10px 12px; }
    .tc-body b { font-size:15px; } .tc-body p { font-size:13px; }
  }
  .toc-more { display:grid; grid-template-columns:repeat(auto-fill,minmax(230px,1fr)); gap:10px; }
  .tm { display:flex; gap:10px; align-items:center; border:1px dashed var(--line); border-radius:12px; padding:10px 12px; text-decoration:none; color:inherit; }
  .tm img { width:38px; height:38px; border-radius:50%; flex:none; }
  .tm b { display:block; font-size:14.5px; } .tm span { font-size:13px; color:var(--sub); }
'''
