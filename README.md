**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# creature_math_02_slime · 슬라임 수학 연구실

> 숫자와 한글 자모로 만든 슬라임이 출렁이고, 통통 튀고, 꿈틀꿈틀 기어가고, 친구와 만나면 하나로 합쳐집니다. 그 움직임 속 수학 일곱 가지를 값을 직접 바꿔 보며 확인하는 연구실 콘텐츠입니다. (시리즈 앞 편: [해파리 수학 연구실](https://adminmrobo.github.io/creature_math_01_jellyfish/))

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

![3D 놀이터: 슬라임 두 마리가 젤리 다리로 이어진 모습](img/preview_merge.webp)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/creature_math_02_slime/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/creature_math_02_slime/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/creature_math_02_slime/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/creature_math_02_slime/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/creature_math_02_slime/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/creature_math_02_slime/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/creature_math_02_slime/index.vi.html) |
<!-- /i18n:langtable -->

## 슬라임 속 수학 (해설 페이지의 7개 장)

| 장 | 엔진 속 이름 | 하는 일 | 수학 |
|---|---|---|---|
| 1 | `rings`, `around`, `dirPoint()` | 위에서 아래 24줄 × 둘레 96개 = 2,304개의 점 자리 | 구면좌표, 축별 늘이기 |
| 2 | `stiff`, `damp`, `springStep()` | 눌렸다 놓으면 출렁이다 멈춤 (k 120, c 4) | 후크의 법칙, 감쇠 |
| 3 | `volume`, `keepVolume()` | 키가 줄면 옆으로 퍼짐 (옆 = 1 ÷ √키) | 부피 보존, 제곱근 |
| 4 | `gravity`, `bounce`, `hop` | 중력 9.8, 튈 때마다 속도 × 0.6, 높이 × 0.36 | 등가속도 운동, 반발 계수, 등비수열 |
| 5 | `wave`, `crawlT`, `stride`, `ripple()` | 몸 위로 앞으로 흐르는 물결, 1.2초에 보폭 0.25 | 진행파 sin(kx − ωt) |
| 6 | `merge`, `field()` | 가까운 두 슬라임이 젤리 다리로 이어짐 (거리 ≤ 2.83R) | 메타볼, 역제곱 |
| 7 | `steps`, `bisect()` | 합쳐진 몸의 겉면을 반씩 좁혀 찾기 (8번 → 1/256) | 이분법 |

몸 겉면은 숫자 0~9, 안쪽 심은 한글 자음, 눈은 'ㅇ', 바닥 쪽은 모음입니다. 가까이 가 보면 보입니다.

## 직접 열어 보기

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

놀이터 주소에 `?n=2`(합쳐지기), `?n=40`(놀이판), `?damp=0`처럼 값을 붙여 미리 정할 수 있습니다.

## 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 첫 화면 — 목차, 영상, 등장인물, 지식 색인, 꾸러미 |
| `ch01.html` ~ `ch07.html` | 해설 7개 장 — 상황 → 왜/조수 수식 → 다이어그램 → 실험 애니메이션 → 뜻·한계 → 파이썬 코드와 실제 출력 → 코드를 만드는 프롬프트와 AI 판단 코너 → 확인 질문 3개 |
| `practice/` | 마지막 장 실전 연습장 — 젤리 쿠션 공장 · 슬라임 트램펄린 쇼 · 물방울 로봇 합체실, 미션 9개 |
| `playground.html` | 3D 놀이터 (1·2·12·40마리, 값 13개) |
| `js/slime-core.js` | 슬라임 엔진 — 계산만 담당. 해설·놀이터·영상이 같은 식을 씀 |
| `js/slime-render.js` | Three.js로 점마다 글자를 찍고 빛을 입힘 |
| `js/anim/ch01~07.js` | 장별 실험 애니메이션 (엔진과 같은 함수 사용) |
| `python/` | 장별 파이썬 코드 7개, AI 코드 검사기 `check_ai.py`, Colab 노트북 `notebooks/` |
| `worksheet/` | 장별 인쇄용 활동지 (질문 3개 · 실험 기록표 · AI 결과 확인표 · 교사용 답) |
| `video/` | 영상과 영상을 만드는 페이지 |
| `data/ontology.json` | 지식 색인·온톨로지·서지 꾸러미 |
| `img/jobs/` | 그림 요청 목록 (GPT 이미지 작업 꾸러미) |
| `build/build.py` | 장 페이지·첫 화면·활동지·노트북·꾸러미 만들기: `python3 build/build.py` |

Three.js r187 (MIT)을 `js/vendor/three/`에 함께 넣어 인터넷 연결 없이도 열립니다.

---

<a id="en"></a>

# creature_math_02_slime · Slime Math Lab

> Slimes made of numbers and Hangul jamo wobble, bounce, wriggle forward, and merge into one when they meet a friend. This is a lab page where you test seven pieces of math hidden in that motion by changing the values yourself. (Previous episode in the series: [Jellyfish Math Lab](https://adminmrobo.github.io/creature_math_01_jellyfish/))

Written by Ahn Sangsun (CEO, M-Robo Inc.)

![3D playground: two slimes connected by a jelly bridge](img/preview_merge.webp)

## Languages

This series is available in the Korean original and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switching: on your first visit to a Korean page, if your browser language is supported, you are moved to that language edition. If you enter through a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the end of the URL to open directly in that language.
- Language edition files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Languages | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/creature_math_02_slime/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/creature_math_02_slime/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/creature_math_02_slime/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/creature_math_02_slime/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/creature_math_02_slime/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/creature_math_02_slime/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/creature_math_02_slime/index.vi.html) |
<!-- /i18n:langtable -->

## Math inside the slime (seven chapters on the explanation pages)

| Ch. | Name inside the engine | What it does | Math |
|---|---|---|---|
| 1 | `rings`, `around`, `dirPoint()` | Point positions on the body: 24 rows from top to bottom × 96 around the circumference = 2,304 points | Spherical coordinates, per-axis stretching |
| 2 | `stiff`, `damp`, `springStep()` | Wobbles when pressed and released, then stops (k 120, c 4) | Hooke's law, damping |
| 3 | `volume`, `keepVolume()` | Spreads sideways when height shrinks (side = 1 ÷ √height) | Volume conservation, square roots |
| 4 | `gravity`, `bounce`, `hop` | Gravity 9.8, velocity × 0.6 per bounce, height × 0.36 | Uniformly accelerated motion, restitution coefficient, geometric sequence |
| 5 | `wave`, `crawlT`, `stride`, `ripple()` | A wave flowing forward over the body, 0.25 step length per 1.2 s | Traveling wave sin(kx − ωt) |
| 6 | `merge`, `field()` | Two nearby slimes connected by a jelly bridge (distance ≤ 2.83R) | Metaballs, inverse square |
| 7 | `steps`, `bisect()` | Narrowing the merged body's surface by halving (8 iterations → 1/256) | Bisection |

The body's outer surface is the digits 0–9, the inner core is Korean consonants, the eyes are 'ㅇ', and the underside is vowels. Get up close and you'll see them.

## Open it yourself

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

You can preset values by appending to the playground URL, e.g. `?n=2` (merge), `?n=40` (stage), `?damp=0`.

## Composition

| Path | Content |
|---|---|
| `index.html` | Front page — table of contents, video, characters, knowledge index, bundle |
| `ch01.html` ~ `ch07.html` | Seven explanation chapters — situation → why / assistant formulas → diagram → experiment animation → meaning and limits → Python code and actual output → prompt for writing the code and an AI-judgment corner → three check questions |
| `practice/` | Final chapter practice room — jelly cushion factory · slime trampoline show · water-drop robot merge room, 9 missions |
| `playground.html` | 3D playground (1, 2, 12, 40 slimes; 13 values) |
| `js/slime-core.js` | Slime engine — handles calculations only. The explanations, playground, and video use the same formulas |
| `js/slime-render.js` | Three.js draws each point as a character and applies lighting |
| `js/anim/ch01~07.js` | Per-chapter experiment animations (using the same functions as the engine) |
| `python/` | Python code for each chapter (7 files), AI code checker `check_ai.py`, Colab notebooks in `notebooks/` |
| `worksheet/` | Printable worksheets per chapter (3 questions · experiment record sheet · AI result check sheet · answer key for teachers) |
| `video/` | Videos and the pages that build them |
| `data/ontology.json` | Knowledge index · ontology · bibliography package |
| `img/jobs/` | Image request list (GPT image work package) |
| `build/build.py` | Build chapter pages, home page, worksheets, notebooks, and packages: `python3 build/build.py` |

Put Three.js r187 (MIT) in `js/vendor/three/` so it opens without an internet connection.

---

<a id="zh"></a>

# creature_math_02_slime · 史莱姆数学实验室

> 用数字和韩文字母做成的史莱姆会晃动、弹跳、扭动爬行，遇到朋友就合为一体。这是一个通过改变数值来确认其中七种数学的实验室内容。（系列上一篇：[水母数学实验室](https://adminmrobo.github.io/creature_math_01_jellyfish/)）

文 · 安尚善（(株)M-Robo 代表）· Ahn Sangsun

![3D 游乐场：两只史莱姆以果冻腿相连的样子](img/preview_merge.webp)

## 语言

本系列可以用韩文原版和 6 种外语版本阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。选择的语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，如果浏览器语言是受支持的语言，会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/creature_math_02_slime/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/creature_math_02_slime/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/creature_math_02_slime/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/creature_math_02_slime/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/creature_math_02_slime/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/creature_math_02_slime/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/creature_math_02_slime/index.vi.html) |
<!-- /i18n:langtable -->

## 史莱姆中的数学（解说页的 7 章）

| 章 | 引擎中的名称 | 作用 | 数学 |
|---|---|---|---|
| 1 | `rings`, `around`, `dirPoint()` | 从上到下 24 行 × 周长 96 个 = 2,304 个点的位置 | 球坐标，按轴拉伸 |
| 2 | `stiff`, `damp`, `springStep()` | 按下松开后晃几下停止（k 120, c 4） | 胡克定律，阻尼 |
| 3 | `volume`, `keepVolume()` | 高度降低时向横向铺开（横向 = 1 ÷ √高度） | 体积守恒，平方根 |
| 4 | `gravity`, `bounce`, `hop` | 重力 9.8，每次弹起速度 × 0.6，高度 × 0.36 | 匀加速运动，恢复系数，等比数列 |
| 5 | `wave`, `crawlT`, `stride`, `ripple()` | 在身体上向前流动的波纹，1.2 秒、步幅 0.25 | 行进波 sin(kx − ωt) |
| 6 | `merge`, `field()` | 靠近的两只史莱姆以果冻腿相连（距离 ≤ 2.83R） | metaball，平方反比 |
| 7 | `steps`, `bisect()` | 在合体后身体的表面上对半缩小区间查找（8 次 → 1/256） | 二分法 |

身体表面是数字0~9，内部的芯是韩文辅音，眼睛是“ㅇ”，底部是元音。凑近看就能看到。

## 直接打开

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

在游乐场地址后加上 `?n=2`（合在一起）、`?n=40`（游戏场）、`?damp=0` 等参数，可以预先设定数值。

## 构成

| 路径 | 内容 |
|---|---|
| `index.html` | 首页 — 目录、视频、角色、知识索引、工具包 |
| `ch01.html` ~ `ch07.html` | 解说 7 章 — 情境 → 为什么/助手公式 → 示意图 → 实验动画 → 含义·局限 → Python 代码与实际输出 → 生成代码的提示词与 AI 判断角落 → 3 个确认问题 |
| `practice/` | 最后一章实战练习场 — 果冻坐垫工厂 · 史莱姆蹦床秀 · 水滴机器人合体室，共 9 个任务 |
| `playground.html` | 3D 游乐场（1·2·12·40 只，13 个数值） |
| `js/slime-core.js` | 史莱姆引擎 — 只负责计算。解说、游乐场、视频使用同一公式 |
| `js/slime-render.js` | 用 Three.js 为每个点绘制字符并加上光影 |
| `js/anim/ch01~07.js` | 各章实验动画（使用与引擎相同的函数） |
| `python/` | 各章Python代码共7个、AI代码检查器`check_ai.py`、Colab笔记本`notebooks/` |
| `worksheet/` | 各章打印用活动单（3道问题·实验记录表·AI结果核对表·教师参考答案） |
| `video/` | 视频与制作视频的页面 |
| `data/ontology.json` | 知识索引·本体·文献包 |
| `img/jobs/` | 图片请求清单（GPT图像作业包） |
| `build/build.py` | 生成章节页面、首页、活动单、笔记本、文献包：`python3 build/build.py` |

将Three.js r187（MIT）一并放入`js/vendor/three/`，即使不联网也能打开。

---

<a id="ja"></a>

# creature_math_02_slime · スライム数学研究室

> 数字と韓国語の字母で作ったスライムが、ぷるぷる揺れ、ぽんぽん跳ね、うねうね這い、仲間と出会うと一つに合わさります。その動きに隠れた数学七つを、値を直接変えながら確かめる研究室コンテンツです。（シリーズ前編: [クラゲ数学研究室](https://adminmrobo.github.io/creature_math_01_jellyfish/)）

文・アン・サンソン（(株)M-Robo 代表）· Ahn Sangsun

![3Dあそび場：ゼリーの脚でつながった二匹のスライム](img/preview_merge.webp)

## 言語

このシリーズは韓国語の原本と外国語版6言語で見ることができます。

- 選び方: 画面上部のメニューにある 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版へ移動します。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの最後に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/creature_math_02_slime/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/creature_math_02_slime/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/creature_math_02_slime/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/creature_math_02_slime/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/creature_math_02_slime/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/creature_math_02_slime/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/creature_math_02_slime/index.vi.html) |
<!-- /i18n:langtable -->

## スライムの中の数学（解説ページの7章）

| 章 | エンジン内の名前 | していること | 数学 |
|---|---|---|---|
| 1 | `rings`, `around`, `dirPoint()` | 上から下へ緯線24本 × 胴まわり96個 = 2,304個の点の位置 | 球面座標、軸ごとの伸ばし |
| 2 | `stiff`, `damp`, `springStep()` | 押して離すと揺れて止まる（k 120, c 4） | フックの法則、減衰 |
| 3 | `volume`, `keepVolume()` | キーが縮むと横に広がる（横 = 1 ÷ √キー） | 体積保存、平方根 |
| 4 | `gravity`, `bounce`, `hop` | 重力 9.8、跳ねるたび速さ × 0.6、高さ × 0.36 | 等加速度運動、反発係数、等比数列 |
| 5 | `wave`, `crawlT`, `stride`, `ripple()` | 体の上を前へ流れる波、一歩 1.2 秒で歩幅 0.25 | 進行波 sin(kx − ωt) |
| 6 | `merge`, `field()` | 近い二匹のスライムがゼリーの脚でつながる（距離 ≤ 2.83R） | メタボール、逆二乗 |
| 7 | `steps`, `bisect()` | 合体した体の表面を半分ずつ狭めて探す（8回 → 1/256） | 二分法 |

体の表面は数字の0〜9、内側の芯はハングルの子音、目は「ㅇ」、底の方は母音です。近づいてよく見ると分かります。

## 直接開いてみる

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

あそび場のアドレスに `?n=2`（合わさる）、`?n=40`（遊び場）、`?damp=0` のように値を付けると、あらかじめ決めておけます。

## 構成

| パス | 内容 |
|---|---|
| `index.html` | 最初の画面 — 目次、動画、登場人物、知識索引、パッケージ |
| `ch01.html` ~ `ch07.html` | 解説7章 — 状況 → なぜ/助手の式 → 図 → 実験アニメーション → 意味・限界 → Pythonコードと実際の出力 → コードを作るプロンプトとAI判定コーナー → 確認問題3問 |
| `practice/` | 最後の章 実戦練習場 — ゼリークッション工場・スライムトランポリンショー・水滴ロボット合体ラボ、ミッション9つ |
| `playground.html` | 3Dあそび場（1・2・12・40匹、値13個） |
| `js/slime-core.js` | スライムエンジン — 計算だけを担当。解説・あそび場・動画が同じ式を使用 |
| `js/slime-render.js` | Three.js で点ごとに文字を描き、光を当てる |
| `js/anim/ch01~07.js` | 章別の実験アニメーション（エンジンと同じ関数を使用） |
| `python/` | 章ごとのPythonコード7本、AIコード検査ツール `check_ai.py`、Colabノートブック `notebooks/` |
| `worksheet/` | 章ごとの印刷用ワークシート（質問3つ・実験記録表・AI結果確認表・教師用の答え） |
| `video/` | 動画と動画を作るページ |
| `data/ontology.json` | 知識索引・オントロジー・書誌パッケージ |
| `img/jobs/` | 画像リクエスト一覧（GPT画像作業パッケージ） |
| `build/build.py` | 章ページ・最初の画面・ワークシート・ノートブック・パッケージの生成: `python3 build/build.py` |

Three.js r187（MIT）を `js/vendor/three/` に一緒に入れておけば、インターネット接続なしでも開けます。

---

<a id="uz"></a>

# creature_math_02_slime · Slaym matematikasi laboratoriyasi

> Raqam va koreys harflaridan yasalgan slaym tebranadi, sakraydi, sudralib yuradi va do'sti bilan uchrashsa bir bo'lib birlashadi. Bu harakatdagi yetti matematikani qiymatlarni o'zgartirib tekshiradigan laboratoriya kontenti. (Seriyaning oldingi qismi: [Medusa matematikasi laboratoriyasi](https://adminmrobo.github.io/creature_math_01_jellyfish/))

Muallif — Ahn Sangsun ((O')M-Robo rahbari) · Ahn Sangsun

![3D o'yin maydoni: ikki slaym jele ko'prik bilan bog'langan holati](img/preview_merge.webp)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida ko'rilishi mumkin.

- Tanlash usuli: ekranning yuqori menyusidagi 🌐 til tanlash oynasi yoki o'ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o'tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi sahifaga o'tiladi. Tarjima manzili orqali kirilsa, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tarjima fayli `nom.til_kodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_02_slime/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_02_slime/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_02_slime/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_02_slime/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_02_slime/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_02_slime/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_02_slime/index.vi.html) |
<!-- /i18n:langtable -->

## Slaym ichidagi matematika (tushuntirish sahifasidagi 7 bob)

| Bob | Dvigatel ichidagi nom | Nima qiladi | Matematika |
|---|---|---|---|
| 1 | `rings`, `around`, `dirPoint()` | Tepadan pastga 24 qator × aylana bo'ylab 96 ta = 2 304 nuqta joyi | Sferik koordinatalar, o'qlar bo'yicha cho'zish |
| 2 | `stiff`, `damp`, `springStep()` | Bosib qo'yib yuborilsa tebranib to'xtaydi (k 120, c 4) | Guk qonuni, so'nish |
| 3 | `volume`, `keepVolume()` | Balandlik kamaysa yonga yoyiladi (yon = 1 ÷ √balandlik) | Hajm saqlanishi, kvadrat ildiz |
| 4 | `gravity`, `bounce`, `hop` | Tortishish 9,8, har sakrashda tezlik × 0,6, balandlik × 0,36 | Tekis tezlanuvchan harakat, qaytish koeffitsienti, geometrik progressiya |
| 5 | `wave`, `crawlT`, `stride`, `ripple()` | Tana bo'ylab oldinga oqadigan to'lqin, 1,2 s da qadam 0,25 | Yurish to'lqini sin(kx − ωt) |
| 6 | `merge`, `field()` | Yaqin ikki slaym jele ko'prik bilan bog'lanadi (masofa ≤ 2,83R) | Metaball, teskari kvadrat |
| 7 | `steps`, `bisect()` | Birlashgan tana sirtini yarimga bo'lib topish (8 marta → 1/256) | Ikkilantirish |

Tananing tashqi yuzasi 0–9 raqamlaridan, ichki oʻzagi koreys undoshlaridan, koʻzi «ㅇ» dan, tubi esa unli harflardan iborat. Yaqinroq borib qarasangiz, koʻrinadi.

## O'zingiz ochib ko'ring

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

O'yin maydoni manziliga `?n=2` (birlashish), `?n=40` (maydon), `?damp=0` kabi qiymat qo'shib oldindan belgilash mumkin.

## Tarkib

| Yo'l | Mazmun |
|---|---|
| `index.html` | Bosh sahifa — mundarija, video, qahramonlar, bilimlar indeksi, to'plam |
| `ch01.html` ~ `ch07.html` | 7 ta tushuntirish bobi — vaziyat → nega/formula → diagramma → tajriba animatsiyasi → ma'no va chegara → Python kodi va haqiqiy chiqish → kod yaratish so'rovi va AI hukmi → 3 ta tekshiruv savoli |
| `practice/` | Oxirgi bob amaliy mashqxona — jele yostiq fabrikasi · slaym batut shousi · tomchi robotlar birlashish xonasi, 9 ta vazifa |
| `playground.html` | 3D o'yin maydoni (1·2·12·40 slaym, 13 ta qiymat) |
| `js/slime-core.js` | Slaym dvigateli — faqat hisoblaydi. Tushuntirish, maydon va video bir xil formulani ishlatadi |
| `js/slime-render.js` | Three.js bilan har nuqtaga harf chizilib, yorug'lik beriladi |
| `js/anim/ch01~07.js` | Har bob tajriba animatsiyasi (dvigatel bilan bir xil funksiyalar) |
| `python/` | 7 ta bob boʻyicha Python kodlari, AI kod tekshiruvchisi `check_ai.py`, Colab daftarchalari `notebooks/` |
| `worksheet/` | Har bob uchun chop etiladigan ishchi varaqlar (3 ta savol · tajriba yozuv jadvali · AI natijasini tekshirish jadvali · oʻqituvchi javoblari) |
| `video/` | Videolar va videolarni yaratish sahifalari |
| `data/ontology.json` | Bilimlar indeksi · ontologiya · bibliografiya toʻplami |
| `img/jobs/` | Rasm soʻrovlari roʻyxati (GPT tasvir ishi toʻplami) |
| `build/build.py` | Bob sahifalari, bosh ekran, ishchi varaqlar, daftarchalar va toʻplamlarni yaratish: `python3 build/build.py` |

Three.js r187 (MIT) ni `js/vendor/three/` ichiga qoʻshing, shunda internetga ulanmasdan ham ochiladi.

---

<a id="ru"></a>

# creature_math_02_slime · Лаборатория математики слаймов

> Слаймы из цифр и букв корейского алфавита колеблются, подпрыгивают, ползают волной и сливаются при встрече. Это исследовательский контент, в котором семь разделов математики из их движения можно проверить, меняя значения. (Предыдущая часть серии: [Лаборатория математики медуз](https://adminmrobo.github.io/creature_math_01_jellyfish/))

Автор — Ан Сансун (генеральный директор M-Robo) · Ahn Sangsun

![Трёхмерная площадка: два слайма, соединённые желейной перемычкой](img/preview_merge.webp)

## Язык

Серия доступна на корейском языке (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли переведённый адрес, он останется без изменений.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/creature_math_02_slime/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/creature_math_02_slime/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/creature_math_02_slime/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/creature_math_02_slime/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/creature_math_02_slime/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/creature_math_02_slime/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/creature_math_02_slime/index.vi.html) |
<!-- /i18n:langtable -->

## Математика внутри слайма (7 глав страницы разбора)

| Глава | Название в движке | Что делает | Математика |
|---|---|---|---|
| 1 | `rings`, `around`, `dirPoint()` | Сверху вниз 24 строки × по окружности 96 = 2304 точки | Сферические координаты, растяжение по осям |
| 2 | `stiff`, `damp`, `springStep()` | Нажал и отпустил — колеблется и останавливается (k 120, c 4) | Закон Гука, затухание |
| 3 | `volume`, `keepVolume()` | Высота уменьшается — растекается вбок (бок = 1 ÷ √высота) | Сохранение объёма, корень |
| 4 | `gravity`, `bounce`, `hop` | Гравитация 9,8, при отскоке скорость × 0,6, высота × 0,36 | Равноускоренное движение, коэффициент восстановления, геометрическая прогрессия |
| 5 | `wave`, `crawlT`, `stride`, `ripple()` | Волна бежит вперёд по телу, за 1,2 с шаг 0,25 | Бегущая волна sin(kx − ωt) |
| 6 | `merge`, `field()` | Близкие слаймы соединяются желейной перемычкой (расстояние ≤ 2,83R) | Метаболы, обратный квадрат |
| 7 | `steps`, `bisect()` | Поверхность слитого тела сужается пополам (8 повторов → 1/256) | Бисекция |

Поверхность тела покрыта цифрами от 0 до 9, внутренний стержень состоит из корейских согласных, глаза — это «ㅇ», а нижняя часть — из гласных. Если подойти поближе, всё это можно разглядеть.

## Открыть самому

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

К адресу площадки можно добавить `?n=2` (слияние), `?n=40` (площадка), `?damp=0` и т. п., чтобы заранее задать значения.

## Состав

| Путь | Содержание |
|---|---|
| `index.html` | Первый экран — оглавление, видео, персонажи, указатель знаний, набор |
| `ch01.html` ~ `ch07.html` | 7 глав разбора — ситуация → почему/формула помощника → схема → анимация опыта → смысл и ограничения → код Python и реальный вывод → промпт, с которым пишут код, и раздел проверки ИИ → 3 контрольных вопроса |
| `practice/` | Последняя глава — практикум: кухня-подушка из желе · батут-шоу слаймов · зал слияния капельных роботов, 9 заданий |
| `playground.html` | 3D-площадка (1, 2, 12, 40 слаймов, 13 значений) |
| `js/slime-core.js` | Движок слаймов — только вычисления. Разбор, площадка и видео используют одну и ту же формулу |
| `js/slime-render.js` | Three.js: символы ставятся в каждую точку и освещаются |
| `js/anim/ch01~07.js` | Анимации опытов по главам (используют те же функции, что и движок) |
| `python/` | Подготовленные по главам Python-коды (7 шт.), ИИ-проверщик кода `check_ai.py`, блокноты Colab в `notebooks/` |
| `worksheet/` | Печатные рабочие листы по главам (3 вопроса · таблица записи опытов · таблица проверки результатов ИИ · ответы для учителя) |
| `video/` | Видео и страницы для создания видео |
| `data/ontology.json` | Указатель знаний · Пакет онтологии и библиографии |
| `img/jobs/` | Список запросов на изображения (рабочий пакет для GPT-изображений) |
| `build/build.py` | Создание страниц глав, первого экрана, рабочих листов, блокнотов и пакетов: `python3 build/build.py` |

Three.js r187 (MIT) вместе с `js/vendor/three/` — открывается без подключения к интернету.

---

<a id="vi"></a>

# creature_math_02_slime · Phòng thí nghiệm toán slime

> Slime làm từ số và chữ cái Hangul rung lên, nảy, bò ngọ nguậy, và khi gặp bạn thì hợp thành một. Đây là nội dung phòng thí nghiệm để kiểm tra bảy kiến thức toán trong chuyển động đó bằng cách tự thay đổi giá trị. (Tập trước của loạt: [Phòng thí nghiệm toán sứa](https://adminmrobo.github.io/creature_math_01_jellyfish/))

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · Ahn Sangsun

![Sân chơi 3D: hai con slime nối với nhau bằng cầu thạch](img/preview_merge.webp)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 phía dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_02_slime/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_02_slime/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_02_slime/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_02_slime/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_02_slime/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_02_slime/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_02_slime/index.vi.html) |
<!-- /i18n:langtable -->

## Toán trong slime (7 chương của trang giải thích)

| Chương | Tên trong engine | Làm gì | Toán học |
|---|---|---|---|
| 1 | `rings`, `around`, `dirPoint()` | Vị trí 2.304 điểm: 24 dòng từ trên xuống × 96 điểm quanh vòng | Tọa độ cầu, kéo giãn theo từng trục |
| 2 | `stiff`, `damp`, `springStep()` | Bị ấn rồi thả thì rung và dừng (k 120, c 4) | Định luật Hooke, tắt dần |
| 3 | `volume`, `keepVolume()` | Khi chiều cao giảm thì nở ngang (ngang = 1 ÷ √chiều cao) | Bảo toàn thể tích, căn bậc hai |
| 4 | `gravity`, `bounce`, `hop` | Trọng lực 9,8, mỗi lần chạm đất tốc độ × 0,6, chiều cao × 0,36 | Chuyển động thẳng nhanh dần đều, hệ số nảy, cấp số nhân |
| 5 | `wave`, `crawlT`, `stride`, `ripple()` | Sóng chạy từ sau ra trước trên thân, 1,2 giây sải 0,25 | Sóng chạy sin(kx − ωt) |
| 6 | `merge`, `field()` | Hai slime gần nhau nối bằng cầu thạch (khoảng cách ≤ 2,83R) | Metaball, bình phương nghịch đảo |
| 7 | `steps`, `bisect()` | Thu hẹp bề mặt khối hợp nhất theo từng nửa (8 lần → 1/256) | Chia đôi |

Lớp vỏ ngoài của cơ thể là các chữ số 0~9, phần lõi bên trong là các phụ âm tiếng Hàn, đôi mắt là chữ 'ㅇ', còn phần sát đáy là các nguyên âm. Lại gần là bạn sẽ thấy.

## Tự mở xem

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

Có thể đặt trước giá trị bằng cách thêm vào địa chỉ sân chơi `?n=2` (hợp nhất), `?n=40` (sân khấu), `?damp=0`.

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — mục lục, video, nhân vật, chỉ mục tri thức, gói bài |
| `ch01.html` ~ `ch07.html` | 7 chương giải thích — tình huống → vì sao/công thức trợ lý → sơ đồ → hoạt ảnh thí nghiệm → ý nghĩa·giới hạn → mã Python và kết quả thật → lời nhắc tạo mã và góc phán quyết AI → 3 câu hỏi kiểm tra |
| `practice/` | Phòng thực hành cuối — xưởng đệm thạch · buổi biểu diễn trampoline slime · phòng hợp thể robot giọt nước, 9 nhiệm vụ |
| `playground.html` | Sân chơi 3D (1·2·12·40 con, 13 giá trị) |
| `js/slime-core.js` | Engine slime — chỉ lo tính toán. Giải thích, sân chơi và video dùng cùng công thức |
| `js/slime-render.js` | Three.js vẽ từng chữ lên từng điểm và đổ sáng |
| `js/anim/ch01~07.js` | Hoạt ảnh thí nghiệm theo chương (dùng cùng hàm với engine) |
| `python/` | 7 chương mã Python, bộ kiểm tra mã AI `check_ai.py`, sổ tay Colab `notebooks/` |
| `worksheet/` | Phiếu hoạt động in được theo chương (3 câu hỏi · bảng ghi thí nghiệm · bảng kiểm kết quả AI · đáp án cho giáo viên) |
| `video/` | Video và trang tạo video |
| `data/ontology.json` | Chỉ mục tri thức · bản thể học · gói thư mục |
| `img/jobs/` | Danh sách yêu cầu hình ảnh (gói làm việc hình ảnh GPT) |
| `build/build.py` | Tạo trang chương, trang đầu, phiếu hoạt động, sổ tay và gói: `python3 build/build.py` |

Đặt Three.js r187 (MIT) vào `js/vendor/three/` để mở được cả khi không có kết nối internet.
