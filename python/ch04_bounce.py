# 4장 통통 튀기 — 중력 9.8, 바닥에서 속도 × 0.6 (반발 계수)
# 실행: python ch04_bounce.py  →  ch04_bounce.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

G, E, HOP, DT = 9.8, 0.6, 4.4, 1 / 30

print("뛰는 속도 4.4 → 최고 높이 = v² ÷ 2g =", round(HOP ** 2 / (2 * G), 3))
v, hs = HOP, []
for k in range(4):
    hs.append(v * v / (2 * G)); v *= E
print("튈 때마다 높이:", [round(h, 3) for h in hs], " (매번 × 0.6² = × 0.36)")
print("첫 비행 시간 = 2v ÷ g =", round(2 * HOP / G, 3), "초")
print("모든 튀기가 끝날 때까지 = 첫 비행 ÷ (1 − 0.6) =", round(2 * HOP / G / (1 - E), 2), "초")

def simulate(e=E, seconds=3.5):
    y, v, T, Y = 0.0, HOP, [], []
    for n in range(int(seconds / DT)):
        v -= G * DT; y += v * DT
        if y < 0:
            y = 0; v = -e * v if v < -0.6 else 0
        T.append((n + 1) * DT); Y.append(y)
    return np.array(T), np.array(Y)

T, Y = simulate()
fig, ax = plt.subplots(figsize=(9, 3.8), dpi=110)
for e, col in ((0.6, "#2f7fb8"), (0.9, "#e0952f"), (0.2, "#e2577f")):
    t, y = simulate(e); ax.plot(t, y, color=col, label=f"bounce e = {e}")
ax.set_xlabel("Time (s)"); ax.set_ylabel("Height above floor"); ax.set_title("Every bounce keeps e of the speed, e^2 of the height")
ax.legend(); ax.grid(alpha=.3); plt.tight_layout(); plt.savefig("ch04_bounce.png")
