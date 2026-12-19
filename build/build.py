# -*- coding: utf-8 -*-
"""장 페이지 7개(ch01~ch07.html)와 꾸러미(data/ontology.json)를 만든다.
python3 build/build.py   (저장소 맨 위에서 실행)
- 파이썬 코드 본문과 실행 결과(출력)는 python/ 폴더의 스크립트를 실제로 돌려서 넣는다."""
import html, json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CAST, CHAPTERS, MORE_QUIZ
import toc_cards

SITE = "https://adminmrobo.github.io/creature_math_02_slime/"
AUTHOR = "안상선"
E = html.escape

def run_py(name):
    d = tempfile.mkdtemp()
    shutil.copy(os.path.join(ROOT, "python", name), d)
    r = subprocess.run([sys.executable, name], cwd=d, capture_output=True, text=True, timeout=300)
    if r.returncode: raise SystemExit(f"{name} 실행 실패\n{r.stderr}")
    return r.stdout.strip()

def say(lines):
    out = []
    for k, t in lines:
        name, img, cls = CAST[k]
        out.append(f'<div class="say {cls}"><img src="{img}" alt="{name}" width="52" height="52"><div class="b"><span class="who">{name}</span>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def nav(cur):
    items = ['<a href="index.html">처음</a>'] + [f'<a href="{c["slug"]}.html"{" class=on" if c["num"] == cur else ""}>{c["num"]} {c["short"]}</a>' for c in CHAPTERS] + ['<a href="practice/">마지막 장 연습장</a>', '<a href="playground.html">놀이터</a>']
    return '<nav class="topnav" aria-label="장 목록">' + "".join(items) + "</nav>"

def chmap(cur):
    parts = []
    for c in CHAPTERS:
        parts.append(f'<span class="{"on" if c["num"] == cur else ""}">{c["num"]} {c["short"]}</span>')
    return '<div class="map" aria-label="전체 지도">' + '<i>→</i>'.join(parts) + "</div>"

def hero(c):
    if os.path.exists(os.path.join(ROOT, c['scene'][0])):
        return f'<figure class="hero"><img src="{c["scene"][0]}" alt="{E(c["scene"][1])}" width="1200" height="675"><figcaption>{E(c["scene"][1])}</figcaption></figure>'
    return f'<figure class="hero pending"><div class="ph">그림 준비 중 — {E(c["scene"][1])}</div></figure>'

def page(c):
    m, w = c["math"], c["why"]
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read()
    out = run_py(c["py"])
    prev_c = next((x for x in CHAPTERS if x["num"] == c["num"] - 1), None)
    next_c = next((x for x in CHAPTERS if x["num"] == c["num"] + 1), None)
    asker = CAST[m["who"]]
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": c["title"], "inLanguage": "ko",
          "author": {"@type": "Person", "name": AUTHOR}, "isPartOf": {"@type": "CreativeWorkSeries", "name": "슬라임 수학 연구실"},
          "teaches": [k for k, _ in c["kg"]], "url": SITE + c["slug"] + ".html"}
    pager = '<div class="pager">' + (f'<a href="{prev_c["slug"]}.html"><small>← 앞 장</small>{prev_c["num"]}장 {E(prev_c["short"])}</a>' if prev_c else '<a href="index.html"><small>← 처음으로</small>슬라임 수학 연구실</a>') \
            + (f'<a class="next" href="{next_c["slug"]}.html"><small>다음 장 →</small>{next_c["num"]}장 {E(next_c["short"])}</a>' if next_c else '<a class="next" href="practice/"><small>마지막 장 →</small>실전 연습장</a>') + "</div>"
    quizzes = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    def qhtml(k, q):
        opts = "".join(f'<button class="opt" data-ok="{1 if ok else 0}">{E(t)}</button>' for t, ok in q["opts"])
        return f'<div class="quiz" data-right="{E(q["right"])}" data-wrong="{E(q["wrong"])}"><b>질문 {k}. {E(q["q"])}</b><div class="opts">{opts}</div><div class="fb" aria-live="polite"></div></div>'
    quiz_html = "".join(qhtml(k + 1, q) for k, q in enumerate(quizzes))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['num']}장 {E(c['title'])} · 슬라임 수학 연구실</title>
<meta name="author" content="{AUTHOR} ((주)M-Robo 대표)">
<meta name="description" content="{E(c['three'][0])}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:title" content="{c['num']}장 {E(c['title'])}">
<meta property="og:description" content="{E(c['three'][0])}">
<meta property="og:image" content="{SITE}img/og_cover.jpg">
<link rel="icon" href="img/favicon.svg">
<meta property="og:type" content="article">
<link rel="stylesheet" href="css/lab.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<main>
{nav(c['num'])}
<div class="kicker">슬라임 수학 연구실 · {c['num']}장</div>
<h1>{E(c['title'])}</h1>
{hero(c)}

<div class="three">
  <h3>처음 오신 분께 — 이 장을 3줄로</h3>
  <ol><li><b>무엇을:</b> {E(c['three'][0])}</li><li><b>왜 중요한가:</b> {E(c['three'][1])}</li><li><b>현장에서는:</b> {E(c['three'][2])}</li></ol>
  <p class="note">코드와 수식을 몰라도 됩니다. 파이썬 코드는 맨 아래 접기 상자에 있습니다.</p>
  {chmap(c['num'])}
</div>
<nav class="jump" aria-label="이 장 안에서 바로 가기"><a href="#situation">① 상황</a><a href="#why">② 왜</a><a href="#diagram">③ 그림</a><a href="#experiment">④ 실험</a><a href="#meaning">⑤ 뜻</a><a href="#python">⑥ 파이썬</a><a href="#prompt">⑦ 프롬프트</a><a href="#quiz">⑧ 질문</a></nav>

<section class="step" id="situation">
  <h2>① 상황 — 오늘의 질문</h2>
  {say(c['open_talk'])}
</section>

<section class="step" id="why">
  <h2>② 왜 이 방법을 쓰나</h2>
  <div class="pair">
    <div class="box why">
      <h3>왜 이 방법을 쓰나</h3>
      <p><b>문제 상황</b> — {E(w['problem'])}</p>
      <p><b>앞 방법의 한계</b> — {E(w['limit'])}</p>
      <p><b>해법</b> — {E(w['fix'])}</p>
      <div class="easy"><b>쉽게 말하면</b> {E(w['easy'])}</div>
    </div>
    <div class="box math">
      <h3>수학 수식을 어려워하는 조수가 대신 물어봅니다</h3>
      <div class="qa"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['q'])}</div></div>
      <p class="school">{E(m['school'])}</p>
      <div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
      <table class="parts"><tr><th>조각</th><th>읽는 법과 뜻</th></tr>{''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a, b in m['parts'])}</table>
      <h3 style="margin-top:12px">숫자로 한 번 해 보기</h3>
      <ul class="calc">{''.join(f'<li>{x}</li>' for x in m['calc'])}</ul>
      <div class="qa" style="margin-top:12px"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['after'])}</div></div>
    </div>
  </div>
  <p class="relax">여기서 한 번 멈춰도 괜찮아요. 위 계산은 아래 실험 패널과 파이썬 코드에서 똑같은 값으로 다시 나옵니다.</p>
</section>

<section class="step" id="diagram">
  <h2>③ 그림으로 보기</h2>
  <figure class="diagram">{c['diagram']}<figcaption>{E(c['diagram_cap'])}</figcaption></figure>
</section>

<section class="step" id="experiment">
  <h2>④ 직접 움직여 보기</h2>
  {say(c['pre_talk'])}
  <div id="anim" data-hint="{E(c['anim_hint'])}" data-alt="{E(c['title'])} 실험 애니메이션"></div>
  <a class="playlink" href="playground.html?{c['playq']}">3D 놀이터에서 이 값 바꿔 보기 →</a>
  <details class="fold"><summary>15초 쇼츠로 다시 보기 <span class="sub">video/shorts/short_ch{c['num']}.mp4</span></summary><div class="in">
    <video src="video/shorts/short_ch{c['num']}.mp4" controls playsinline preload="none" style="width:100%;max-width:300px;display:block;margin:0 auto;border-radius:12px;border:1px solid var(--line)" aria-label="{c['num']}장 15초 쇼츠: 질문, 실험 화면, 숫자 자막 세 개"></video>
  </div></details>
</section>

<section class="step" id="meaning">
  <h2>⑤ 이 숫자가 뜻하는 것</h2>
  <div class="cols"><div><h3>일상으로 치면</h3><p>{E(c['daily'])}</p></div><div><h3>현장에서는</h3><p>{E(c['field'])}</p></div></div>
  <div class="limit"><h3>이 방법의 한계 — 여기서는 단순하게 봤어요</h3><p>{E(c['limit'])}</p>{c.get('limit_ref', '')}</div>
</section>

<section class="step" id="python">
  <h2>⑥ 파이썬으로 같은 값 확인하기</h2>
  <p>아래 코드는 이 장의 계산을 그대로 옮긴 것입니다. 실제로 실행한 출력과 그림을 함께 실었습니다.</p>
  <details class="fold"><summary>교안의 파이썬 코드로 보면 (몰라도 됩니다) <span class="sub">python/{c['py']}</span></summary><div class="in">
    <table class="parts"><tr><th>코드 한 줄</th><th>뜻</th></tr>{''.join(f'<tr><td><code>{E(a)}</code></td><td>{E(b)}</td></tr>' for a, b in c['pyline'])}</table>
    <pre class="code"><code>{E(code)}</code></pre>
    <h3>실행하면 나오는 출력</h3>
    <div class="out">{E(out)}</div>
  </div></details>
  <p><a class="playlink" href="https://colab.research.google.com/github/{REPO}/blob/main/python/notebooks/{c['py'].replace('.py', '.ipynb')}">Colab에서 바로 실행하기 (설치 없이) →</a></p>
  <figure class="result"><img src="{c['pyimg']}" width="990" height="418" alt="{E(c['title'])} 파이썬 실행 결과 그래프" loading="lazy"><figcaption class="kicker">python/{c['py']} 실행 결과</figcaption></figure>
</section>

<section class="step" id="prompt">
  <h2>⑦ 이 코드를 AI에게 만들게 하려면</h2>
  <div class="prompt"><h3>코드를 만드는 프롬프트</h3><button class="btn copy">프롬프트 복사</button><pre>{E(c['prompt'])}</pre></div>
  <div class="aicheck"><h3>AI 판단 코너 — AI가 낸 코드에서 이것부터 확인하세요</h3><ol>{''.join(f'<li>{E(x)}</li>' for x in c['aicheck'])}</ol>
  <p class="kicker" style="margin:8px 0 0">위 목록은 이런 코드를 만들 때 흔히 생기는 실수 유형입니다. 실제로 확인하려면 AI가 만든 코드를 <code>ai.py</code>로 저장하고 <a href="python/check_ai.py">check_ai.py</a>로 기준값과 대조하세요: <code>python check_ai.py {c['slug']} ai.py</code></p></div>
</section>

<section class="step" id="quiz">
  <h2>⑧ 확인 질문</h2>
  {quiz_html}
  <p><a class="playlink" href="worksheet/{c['slug']}.html">인쇄용 활동지 (질문 3개 · 실험 기록표 · AI 결과 확인표 · 교사용 답) →</a></p>
  {say([('doctor', c['close'])])}
</section>

{pager}

<section id="kg" aria-label="지식 색인">
  <h3>지식 색인</h3>
  <dl>{''.join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in c['kg'])}</dl>
  <p class="kicker">모든 장의 개념과 관계는 <a href="index.html#export">처음 페이지의 꾸러미</a>에서 받을 수 있습니다.</p>
</section>

<footer class="foot">글 · {AUTHOR} (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표 · 그림: GPT 이미지 · 엔진 <a href="js/slime-core.js">slime-core.js</a></footer>
</main>
<script type="module">
import {{ initPage }} from './js/chapter.js';
import {{ mount }} from './js/anim/{c['slug']}.js';
initPage(); mount(document.getElementById('anim'));
</script>
</body>
</html>
"""


REPO = "adminmrobo/creature_math_02_slime"
TRY = {
 1: ["위에서 아래 줄 수를 3으로", "줄 수를 24로", "짚어 볼 줄을 1과 12로"],
 2: ["깎는 힘 c를 0으로 하고 꾹 누르기", "용수철 세기 k를 30으로", "k를 400으로"],
 3: ["부피 지키기를 끄고 꾹 누르기", "키를 0.5까지 누르기", "키를 1.44로 늘이기"],
 4: ["반발 계수를 0.9로", "반발 계수를 0.2로", "중력을 1.6(달)으로"],
 5: ["한 걸음 시간을 0.6초로", "'물결 방향 거꾸로'를 켜기", "물결 높이를 0으로"],
 6: ["두 슬라임 거리를 3.0과 2.5로", "거리를 2.83 근처에서 천천히", "기준값을 0.5로"],
 7: ["반복 횟수를 1, 2, 8로", "이웃 거리를 2.6으로", "이웃 거리를 4.0으로"],
}

def notebook(c):
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read().rstrip() + "\nplt.show()\n"
    font = ("# Colab에서 한글 글꼴 준비 (다른 곳에서는 건너뜀)\ntry:\n    import google.colab  # noqa: F401\n    import subprocess\n"
            "    subprocess.run('apt-get -qq install -y fonts-nanum > /dev/null', shell=True)\n"
            "    import matplotlib.font_manager as fm\n    fm.fontManager.addfont('/usr/share/fonts/truetype/nanum/NanumGothic.ttf')\nexcept ImportError:\n    pass\n")
    md = (f"# {c['num']}장 {c['title']}\n\n슬라임 수학 연구실 · 글 안상선 ((주)M-Robo 대표)\n\n"
          f"- 해설: {SITE}{c['slug']}.html\n- 이 노트북은 저장소의 `python/{c['py']}`와 같은 코드입니다. 위에서부터 차례로 실행하세요.\n- 그래프의 제목·축·범례는 한글 글꼴 없이도 보이도록 영어로 되어 있습니다.\n")
    md2 = ("## AI가 만든 코드 확인하기\n\n장 페이지 ⑦의 프롬프트로 AI가 만든 코드를 `ai.py`로 저장한 뒤, 저장소의 `python/check_ai.py`로 기준값과 맞는지 볼 수 있습니다.\n\n"
           f"```\npython check_ai.py ch0{c['num']} ai.py\n```")
    ids = iter(f"c{c['num']}-{k}" for k in range(10))
    cell = lambda t, src: {"cell_type": t, "id": next(ids), "metadata": {}, "source": src.splitlines(True), **({"outputs": [], "execution_count": None} if t == "code" else {})}
    return {"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}},
            "cells": [cell("markdown", md), cell("code", code), cell("markdown", md2)]}

def worksheet(c):
    qs = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    qhtml = "".join(f'<li><p>{E(q["q"])}</p><ol type="a">' + "".join(f"<li>{E(t)}</li>" for t, _ in q["opts"]) + '</ol><p class="blank">내 답과 이유: </p></li>' for q in qs)
    rows = "".join(f"<tr><td>{E(t)}</td><td></td><td></td></tr>" for t in TRY[c["num"]])
    ans = "".join(f'<li>{E(next(t for t, ok in q["opts"] if ok))} — {E(q["right"])}</li>' for q in qs)
    m = c["math"]
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>활동지 {c['num']}장 · 슬라임 수학 연구실</title><link rel="icon" href="../img/favicon.svg">
<style>
 body {{ font-family:'Pretendard','Noto Sans KR','Malgun Gothic',sans-serif; color:#1b2430; max-width:760px; margin:24px auto; padding:0 18px; line-height:1.7; }}
 h1 {{ font-size:22px; margin:0 0 4px; }} h2 {{ font-size:16px; margin:22px 0 8px; border-bottom:1px solid #d7dee6; padding-bottom:4px; }}
 .meta {{ color:#5b6878; font-size:13px; }} .name {{ display:flex; gap:24px; margin:12px 0; font-size:14px; }} .name span {{ flex:1; border-bottom:1px solid #9aa8b6; }}
 table {{ width:100%; border-collapse:collapse; font-size:14px; }} td, th {{ border:1px solid #c9d3dd; padding:8px; vertical-align:top; height:34px; }} th {{ background:#f3f6f9; text-align:left; }}
 .blank {{ border-bottom:1px dashed #9aa8b6; min-height:44px; color:#5b6878; font-size:13px; }} .formula {{ font-family:ui-monospace,monospace; background:#fffaf2; border:1px dashed #e7cfa6; padding:8px 10px; border-radius:6px; }}
 .no-print {{ margin:10px 0; }} .teacher {{ break-before:page; page-break-before:always; }}
 @media print {{ .no-print {{ display:none; }} body {{ margin:0 auto; }} }}
</style></head><body>
<div class="no-print"><button onclick="print()">인쇄하기</button> · <a href="../{c['slug']}.html">{c['num']}장 해설로</a></div>
<div class="meta">슬라임 수학 연구실 · 활동지</div>
<h1>{c['num']}장 {E(c['title'])}</h1>
<div class="name"><span>이름: </span><span>날짜: </span></div>
<p><b>오늘의 목표</b> — {E(c['three'][0])}</p>
<h2>1. 식을 말로 풀기</h2>
<div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
<p class="blank">이 식이 하는 일을 한 문장으로: </p>
<h2>2. 실험 기록 (해설 페이지 ④ 또는 놀이터에서)</h2>
<table><tr><th style="width:34%">바꾼 것</th><th>보인 것</th><th style="width:30%">왜 그럴까?</th></tr>{rows}</table>
<h2>3. 확인 질문</h2><ol>{qhtml}</ol>
<h2>4. AI 결과 확인 (해설 페이지 ⑦의 프롬프트)</h2>
<table><tr><th style="width:30%">쓴 AI와 날짜</th><th>기준값 일치 (check_ai.py)</th><th>빼먹은 것·틀린 것</th></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>
<div class="teacher"><h2>교사용 답</h2><ol>{ans}</ol><p class="meta">숫자는 저장소의 python/{c['py']} 실행 결과와 같습니다. 글 · 안상선 ((주)M-Robo 대표)</p></div>
</body></html>"""

def ontology():
    nodes, edges = [], []
    for c in CHAPTERS:
        cid = f"ch{c['num']:02d}"
        nodes.append({"id": cid, "type": "Chapter", "label": f"{c['num']}장 {c['title']}", "url": SITE + c["slug"] + ".html"})
        for k, d in c["kg"]:
            nodes.append({"id": k, "type": "Concept", "label": k, "definition": d})
            edges.append({"from": cid, "to": k, "rel": "teaches"})
        if c["num"] > 1: edges.append({"from": f"ch{c['num']-1:02d}", "to": cid, "rel": "leadsTo"})
    edges += [{"from": "후크의 법칙", "to": "부피 보존", "rel": "drives"}, {"from": "반발 계수", "to": "후크의 법칙", "rel": "drives"},
              {"from": "구면좌표", "to": "축별 늘이기", "rel": "shapedBy"}, {"from": "메타볼", "to": "이분법", "rel": "solvedBy"},
              {"from": "진행파", "to": "각진동수", "rel": "uses"}]
    seen, uniq = set(), []
    for n in nodes:
        if n["id"] not in seen: seen.add(n["id"]); uniq.append(n)
    return {"series": "슬라임 수학 연구실 (creature_math_02_slime)", "author": AUTHOR, "url": SITE, "language": "ko",
            "nodes": uniq, "edges": edges,
            "bibliography": [
                {"title": "A Generalization of Algebraic Surface Drawing", "note": "Blinn, J. F. (1982), ACM Transactions on Graphics 1(3), 235–256 — 6장 메타볼(블롭)의 시작"},
                {"title": "The Illusion of Life: Disney Animation", "note": "Thomas, F. & Johnston, O. (1981) — 3장 찌그러짐과 늘어남(squash and stretch)"},
                {"title": "FIBA Official Basketball Rules — Equipment", "note": "공을 1,800 mm에서 떨어뜨려 1,200~1,400 mm 튀어야 함 — 4장 현장 예"},
                {"title": "Three.js UnrealBloomPass", "note": "빛 번짐 구현, MIT License"}]}

if __name__ == "__main__":
    for c in CHAPTERS:
        with open(os.path.join(ROOT, c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(page(c))
        print("wrote", c["slug"] + ".html")
    os.makedirs(os.path.join(ROOT, "python", "notebooks"), exist_ok=True); os.makedirs(os.path.join(ROOT, "worksheet"), exist_ok=True)
    for c in CHAPTERS:
        nb = c["py"].replace(".py", ".ipynb")
        with open(os.path.join(ROOT, "python", "notebooks", nb), "w", encoding="utf-8") as f: json.dump(notebook(c), f, ensure_ascii=False, indent=1)
        with open(os.path.join(ROOT, "worksheet", c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(worksheet(c))
    print("wrote notebooks, worksheets")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "ontology.json"), "w", encoding="utf-8") as f: json.dump(ontology(), f, ensure_ascii=False, indent=1)
    print("wrote data/ontology.json")


# ── 첫 화면 ────────────────────────────────────────────────
GALLERY = [
    ("img/scene_01_sia_rings.webp", "1장 구면좌표", "시아의 돋보기 속에서 점들이 둘레를 도는 고리와 위아래 줄로 늘어서 있습니다. 위에서 몇 번째 줄, 둘레 몇 번째 자리, 두 숫자면 점 하나가 정해집니다."),
    ("img/scene_02_haru_poke.webp", "2장 탱탱함", "하루가 찌르자 쏙 들어갔다가 용수철처럼 출렁입니다. 되미는 힘과 깎는 힘 두 가지면 말랑함이 생깁니다."),
    ("img/scene_03_moa_squeeze.webp", "3장 부피", "모아가 누르자 낮아진 만큼 옆으로 퍼집니다. 옆 배율은 1 ÷ √키입니다."),
    ("img/scene_04_bounce_merge.webp", "4장 튀기 · 6장 합쳐지기", "계단을 통통 내려오는 슬라임과 젤리 다리로 이어진 둘. 같은 바닥에서 튄다면 높이는 튈 때마다 0.36배로 줄어듭니다."),
]

def index():
    head = open(os.path.join(ROOT, "build", "index_head.html"), encoding="utf-8").read()
    cover = "img/cover_slime.webp"
    hero = (f'<a class="hero" href="playground.html"><img src="{cover}" alt="연구실 식구 픽셀 표지: 하얀 연구실 놀이 판 위에서 슬라임 봇이 통통 튀어 오르고, 유리 판 안의 슬라임 둘은 합쳐지는 중이다. 하루는 손가락으로 찌르고, 시아는 돋보기를 대고, 모아는 작은 슬라임을 두 손에 안았다. 박사가 가리키며 주판봇은 주판을 들고, 초파리는 튀어 오른 슬라임에 다리가 붙었다" width="1600" height="900"></a>'
            if os.path.exists(os.path.join(ROOT, cover)) else
            '<a class="hero" href="playground.html"><img src="img/preview_swarm.webp" alt="3D 놀이터에서 숫자와 자모로 만든 슬라임 40마리가 놀이판 위를 기어가고 튀는 화면" width="1600" height="900"></a>')
    toc = toc_cards.cards(CHAPTERS, CAST, E)
    ws = " · ".join(f'<a href="worksheet/{c["slug"]}.html">{c["num"]}장</a>' for c in CHAPTERS)
    shorts = " · ".join(f'<a href="video/shorts/short_ch{c["num"]}.mp4">{c["num"]}장</a>' for c in CHAPTERS)
    gal = "".join(f'<figure><img src="{s}" alt="{E(t)}" loading="lazy"><figcaption><b>{E(k)}</b> — {E(t)}</figcaption></figure>' for s, k, t in GALLERY if os.path.exists(os.path.join(ROOT, s)))
    gal = f'<h2>슬라임 봇 개발 및 테스트 과정</h2><div class="cast">{gal}</div>' if gal else '<h2>슬라임 봇 개발 및 테스트 과정</h2><p class="relax">장면 그림은 준비 중입니다. 그동안 식구들은 아래 등장인물과 각 장의 대화창에서 만날 수 있습니다.</p>'
    kg = "\n".join(f'<dt>{E(a)}</dt><dd>{E(b)} <a href="{c["slug"]}.html">({c["num"]}장)</a></dd>' for c in CHAPTERS for a, b in c["kg"])
    vid = os.path.exists(os.path.join(ROOT, "video", "slime_build.mp4"))
    videos = f"""
  <h2>영상 — 코드 한 줄마다 완성되는 슬라임 (40초)</h2>
  <video src="video/slime_build.mp4" poster="video/poster.webp" controls playsinline preload="none" style="width:100%;max-width:400px;display:block;margin:0 auto;border-radius:14px;border:1px solid var(--line)" aria-label="코드가 한 줄씩 늘어날 때마다 슬라임이 점, 출렁임, 부피, 튀기, 기어가기, 합쳐지기 순서로 완성되고 마지막에 40마리가 노는 40초 세로 영상"></video>
  <p style="font-size:13px;color:var(--sub);text-align:center">화면 아래 코드는 장별 요약 코드입니다. 실제 계산은 <a href="js/slime-core.js">slime-core.js</a>와 장마다 실린 파이썬 코드에 있습니다. 영상은 <a href="video/render.html">video/render.html</a>로 한 장면씩 그려 만들었습니다.</p>
  <h2>영상 모음</h2>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px">
    <figure style="margin:0"><video src="video/ng_fruitfly.mp4" poster="video/poster_ng.webp" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="초파리의 NG 모음 30초"></video><figcaption style="font-size:13px;color:var(--sub)">초파리의 NG 모음 (30초) — 깎는 힘 0, 부피 안 지키기, 반발 0.95, 이분법 한 번만</figcaption></figure>
    <figure style="margin:0;grid-column:span 2"><video src="video/cinematic_16x9.mp4" poster="video/poster_cinematic.webp" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="가로 30초 시네마틱: 숫자와 자모로 만든 슬라임 40마리가 놀이판 위에서 튀고 기어가고 합쳐지는 장면"></video><figcaption style="font-size:13px;color:var(--sub)">가로 시네마틱 (30초) — 놀이판 위 40마리</figcaption></figure>
  </div>
  <p style="font-size:14px;margin-top:12px">장별 15초 쇼츠: {shorts}</p>
""" if vid else '\n  <h2>영상</h2><p class="relax">영상(40초 빌드, 장별 쇼츠 7편, NG 모음, 시네마틱)은 준비 중입니다.</p>\n'
    return head + f"""
<main>
  <div class="tag">creature_math_02 · 슬라임</div>
  <h1>슬라임 수학 연구실</h1>
  <p class="by">글 · 안상선 ((주)M-Robo 대표)</p>

  {hero}

  <div class="cta">
    <a class="main" href="playground.html">3D 놀이터 열기</a>
    <a class="sub" href="playground.html?n=2">2마리 합쳐지기로 열기</a>
    <a class="sub" href="playground.html?n=40">40마리 놀이판으로 열기</a>
    <a class="sub" href="https://github.com/{REPO}">저장소 보기</a>
  </div>

  <p>이 슬라임은 겉면이 숫자 0~9, 안쪽 심이 한글 자음, 눈이 'ㅇ', 바닥 쪽이 모음으로 되어 있습니다. 눌리면 출렁이다 멈추고, 키가 줄면 옆으로 퍼지고, 통통 튀다가 바닥에 내려앉아 꿈틀꿈틀 기어가고, 가까운 친구와 만나면 하나로 이어집니다. 이 움직임은 모두 몇 줄의 수학으로 계산됩니다. 놀이터에서 값을 바꿔 보고, 아래 일곱 장에서 그 수학을 하나씩 확인해 보세요.</p>

  <div class="three" style="border:1px solid var(--line);background:#f6f8fb;border-radius:14px;padding:18px 20px;margin:20px 0">
    <h3 style="margin:0 0 8px;font-size:15px">처음 오신 분께 — 이 연구실을 3줄로</h3>
    <ol style="margin:0;padding-left:20px">
      <li><b>무엇을:</b> 숫자와 한글 자모로 만든 슬라임이 말랑하게 움직이는 원리를 일곱 장으로 나눠 봅니다.</li>
      <li><b>왜 중요한가:</b> 점 찍기, 용수철, 부피, 중력과 튀기, 물결, 합쳐지기, 겉면 찾기 — 게임과 영화의 말랑한 물체를 만드는 기본 수학이 모두 들어 있습니다.</li>
      <li><b>현장에서는:</b> 자동차 서스펜션, 애니메이션, 스포츠 장비 규격, 뱀 로봇, 의료 영상, 계산기의 방정식 풀이에서 같은 계산을 씁니다.</li>
    </ol>
    <p style="font-size:13px;color:var(--sub);margin:8px 0 0">코드와 수식을 몰라도 됩니다. 장마다 그림 → 움직이는 실험 → 숫자 한 번 → 파이썬 코드(접기) → 그 코드를 만드는 프롬프트 순서로 갑니다.</p>
  </div>

  <h2 id="toc">목차 — 슬라임 속 수학 일곱 가지</h2>
  <div class="toc-grid">
{toc}
  </div>
  <div class="toc-more">
    <a class="tm" href="practice/"><img src="img/cast/fruitfly.webp" alt="초파리" width="38" height="38"><div><b>마지막 장 · 실전 연습장</b><span>젤리 쿠션 공장 · 트램펄린 쇼 · 물방울 로봇 합체실, 미션 9개</span></div></a>
    <a class="tm" href="playground.html"><img src="img/cast/haru.webp" alt="하루" width="38" height="38"><div><b>3D 놀이터</b><span>일곱 가지를 한꺼번에 바꿔 보기</span></div></a>
    <div class="tm"><img src="img/cast/jupanbot.webp" alt="주판봇" width="38" height="38"><div><b>수업 자료</b><span>인쇄용 활동지 {ws} · <a href="python/check_ai.py">AI 코드 검사기</a></span></div></div>
  </div>
{videos}
  {gal}

  <h2>등장인물</h2>
  <div class="people">
    <div class="pp"><img src="img/cast/doctor.webp" alt="박사: 흰 가운에 안경을 쓴 연구실 책임자" width="72" height="72" loading="lazy"><div><b>박사</b><p>연구실 책임자이자 친절한 선생님. 장마다 질문으로 문을 엽니다.</p></div></div>
    <div class="pp"><img src="img/cast/jupanbot.webp" alt="주판봇: 주판을 든 계산 로봇" width="72" height="72" loading="lazy"><div><b>주판봇</b><p>계산은 빠르지만 성급하게 확신합니다. 'AI가 낸 결과'를 맡습니다.</p></div></div>
    <div class="pp"><img src="img/cast/fruitfly.webp" alt="초파리: 고글을 쓴 장난꾸러기 초파리" width="72" height="72" loading="lazy"><div><b>초파리</b><p>의심이 많습니다. "이걸 눌러 봐"로 실험을 망가뜨려 원리를 드러냅니다.</p></div></div>
    <div class="pp"><img src="img/cast/haru.webp" alt="하루: 번 머리 둘에 앞머리 가운데 남색 줄이 있는 조수" width="72" height="72" loading="lazy"><div><b>하루</b><p>조수. 직접 눌러 보고 찔러 보며 묻습니다.</p></div></div>
    <div class="pp"><img src="img/cast/sia.webp" alt="시아: 긴 머리의 차분한 조수" width="72" height="72" loading="lazy"><div><b>시아</b><p>조수. 돋보기로 자세히 보고 숫자를 확인합니다.</p></div></div>
    <div class="pp"><img src="img/cast/moa.webp" alt="모아: 흰 프릴 머리띠와 왼쪽 귀 위 흰 리본을 한 조수" width="72" height="72" loading="lazy"><div><b>모아</b><p>조수. 실험 결과를 보고하고 일상 예로 바꿔 말합니다.</p></div></div>
  </div>

  <h2>실제 놀이터 화면</h2>
  <a class="shot" href="playground.html?n=40"><img src="img/preview_swarm.webp" alt="3D 놀이터에서 숫자와 자모로 만든 슬라임 40마리가 놀이판 위에 있는 화면" loading="lazy"></a>
  <a class="shot" href="playground.html?n=2"><img src="img/preview_merge.webp" alt="3D 놀이터에서 슬라임 두 마리가 젤리 다리로 이어진 화면. 겉면의 숫자와 눈 'ㅇ'이 보인다" loading="lazy"></a>

  <section id="refs" style="margin-top:32px">
    <h2>함께 읽으면 좋은 글 (참고 학습)</h2>
    <p style="font-size:14px;color:var(--sub)">같은 연구실 식구들이 진행하는 다른 해설입니다. 장을 읽다가 더 알고 싶은 개념이 생기면 이어서 보세요.</p>
    <h3 style="font-size:16px;margin:16px 0 6px">같은 시리즈 · 생물 움직임 수학</h3>
    <ul class="rf">
      <li><span class="rf-tag">01</span> <a href="https://adminmrobo.github.io/creature_math_01_jellyfish/">해파리 수학 연구실</a> — 구면좌표·박동·촉수·원근</li>
      <li><span class="rf-tag">03</span> <a href="https://adminmrobo.github.io/creature_math_03_amoeba/">아메바 수학 연구실</a> — 거리장·분열</li>
      <li><span class="rf-tag">04</span> <a href="https://adminmrobo.github.io/creature_math_04_virus/">바이러스 수학 연구실</a> — 가상의 바이러스 봇과 퍼짐 모형</li>
    </ul>
    <h3 style="font-size:16px;margin:16px 0 6px">장별로 이어 읽기 · adminmrobo.github.io</h3>
    <ul class="rf">
      <li><span class="rf-tag">1장 구면좌표</span> <a href="https://adminmrobo.github.io/sphere_tag_lab/">구슬 행성 술래잡기</a> — 위도·경도를 3차원 좌표로 바꾸는 법을 둥근 땅 위 길 찾기로 다시 봅니다.</li>
      <li><span class="rf-tag">1장 구면좌표</span> <a href="https://adminmrobo.github.io/vector_calculus_lab/01_differential.html">∇ 네 형제 · ∇ 특별편</a> — 원통 좌표와 구 좌표를 화살표로 읽는 법입니다.</li>
      <li><span class="rf-tag">2장 탱탱함</span> <a href="https://adminmrobo.github.io/lagrangian_hamiltonian_lab/01_lagrangian.html">두 장의 지도 · 라그랑지안</a> — "모든 바닥은 용수철"과 뉴턴 법칙이 어디서 나오는지 봅니다.</li>
      <li><span class="rf-tag">2·4장 한 걸음씩 계산</span> <a href="https://adminmrobo.github.io/optimization_3d_map/first_step_2.html">최적화 첫걸음 ②</a> — 미분방정식을 계단처럼 한 걸음씩 푸는 오일러 방법입니다.</li>
      <li><span class="rf-tag">3장 부피</span> <a href="https://adminmrobo.github.io/drawing_lab_fun/03_motion.html">웃음 편 · 움직임</a> — 애니메이션의 찌그러짐과 늘어남, 부피를 지키며 눌리는 그림입니다.</li>
      <li><span class="rf-tag">6장 합쳐지기</span> <a href="https://adminmrobo.github.io/covariant_chase_lab/practice/inverse_square.html">역제곱 법칙과 휘어진 면</a> — 메타볼 기운 R²/d²와 같은 꼴, 멀어질수록 약해지는 신호입니다.</li>
      <li><span class="rf-tag">7장 이분법</span> <a href="https://adminmrobo.github.io/fish_market_learning_epoch_etc/02_loss_and_gradient.html">손실과 기울기 · 뉴턴법</a> — 반씩 자르는 대신 기울기로 답에 더 빨리 다가가는 방법입니다.</li>
      <li><span class="rf-tag">3D 놀이터</span> <a href="https://adminmrobo.github.io/ai_rendering/">AI 렌더링 연구실 3부작</a> — 점과 빛으로 화면을 그리는 렌더링을 AI 쪽에서 봅니다.</li>
    </ul>
    <h3 style="font-size:16px;margin:16px 0 6px">분야별 목록 · ahnboat.xyz 연구실 서버</h3>
    <ul class="rf">
      <li><a href="https://ahnboat.xyz/#/lab-server/rack05/mathematics/calculus">경제·수학·최적화 › 수학 › 미분과 적분</a> — 2·4·7장의 변화율과 한 걸음씩 계산</li>
      <li><a href="https://ahnboat.xyz/#/lab-server/rack05/coordinate-space">경제·수학·최적화 › 좌표 공간</a> — 1장 구면좌표와 이어지는 공간 해설</li>
      <li><a href="https://ahnboat.xyz/#/lab-server/rack03/generation/ai-rendering">AI 감각·생성 › 만들어 내기 › AI 렌더링</a> — 3D 놀이터의 렌더링</li>
      <li><a href="https://ahnboat.xyz/#/lab-server/rack03/character-design">AI 감각·생성 › 캐릭터 디자인</a> — 찌그러짐·늘어남 같은 움직임 그리기</li>
    </ul>
  </section>

  <section id="kg" style="margin-top:36px">
    <h2>지식 색인</h2>
    <dl style="display:grid;grid-template-columns:max-content 1fr;gap:4px 14px;font-size:14px">{kg}</dl>
  </section>
  <section id="export" style="margin-top:28px">
    <h2>꾸러미 (온톨로지·서지)</h2>
    <p style="font-size:14px">장·개념·관계(앞 장 → 다음 장, 반발 → 용수철 → 부피, 메타볼 → 이분법 등)와 참고 문헌을 JSON 하나로 묶었습니다. <a href="data/ontology.json" download>ontology.json 받기</a></p>
  </section>

  <footer>
    글 · 안상선 (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표<br>
    creature_math_02_slime · 엔진 <a href="js/slime-core.js">slime-core.js</a> · 그리기 Three.js (MIT) · 시리즈 앞 편 <a href="https://adminmrobo.github.io/creature_math_01_jellyfish/">해파리 수학 연구실</a>
  </footer>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f: f.write(index())
    print("wrote index.html")
