# 1장 점 자리 — 각도 두 개(θ, φ)로 슬라임 몸 위 2,304개 점의 자리 정하기
# 실행: python ch01_sphere.py  →  ch01_sphere.png
import numpy as np
import matplotlib.pyplot as plt
# 그래프 글자는 영어로 둡니다 (Colab 등 한글 글꼴이 없는 곳에서도 깨지지 않게)
plt.rcParams["axes.unicode_minus"] = False

RINGS, AROUND = 24, 96                       # 위에서 아래 24줄 × 둘레 96개
WIDE, TOP, BASE = 1.15, 0.9, 0.35            # 몸 모양: 옆으로 1.15배, 위는 0.9배, 아래는 0.35배(바닥에 퍼짐)

i = np.arange(1, RINGS + 1)                  # 1~24번째 줄 (꼭대기·바닥 한가운데는 뺌)
j = np.arange(AROUND)
TH, PH = np.meshgrid(np.pi * i / (RINGS + 1), 2 * np.pi * j / AROUND)
x, y, z = np.sin(TH) * np.cos(PH), np.cos(TH), np.sin(TH) * np.sin(PH)
print("점 개수:", x.size)

th6, ph = np.pi * 6 / (RINGS + 1), np.pi / 2          # 6번째 줄, 둘레 24번째(90°)
d = np.array([np.sin(th6) * np.cos(ph), np.cos(th6), np.sin(th6) * np.sin(ph)])
print("6번째 줄 θ =", round(th6, 3), "라디안 =", round(np.degrees(th6), 1), "도")
print("방향 (x, y, z) =", np.round(d, 3))
shape = d * np.array([WIDE, TOP, WIDE])
print("슬라임 모양을 입힌 자리 =", np.round(shape, 3))

sy = np.where(y > 0, TOP, BASE)
fig = plt.figure(figsize=(9, 4), dpi=110)
a = fig.add_subplot(1, 2, 1, projection="3d")
a.scatter(x * WIDE, z * WIDE, y * sy, s=1, c=y, cmap="winter")
a.set_title("2,304 dots: 24 rings x 96 around"); a.set_box_aspect((1, 1, 0.55)); a.set_axis_off()
b = fig.add_subplot(1, 2, 2)
t = np.linspace(0, np.pi, 200)
b.plot(np.sin(t) * WIDE, np.cos(t) * np.where(np.cos(t) > 0, TOP, BASE), color="#2f7fb8")
b.plot(np.sin(np.pi * i / (RINGS + 1)) * WIDE, np.cos(np.pi * i / (RINGS + 1)) * np.where(np.cos(np.pi * i / (RINGS + 1)) > 0, TOP, BASE), "o", ms=3, color="#e0952f")
b.set_title("Side view: one dot per ring"); b.set_aspect("equal"); b.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch01_sphere.png")
