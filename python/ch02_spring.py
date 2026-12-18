# 2장 탱탱함 — 감쇠 용수철: 가속도 = −k × (키 − 1) − c × 속도
# 실행: python ch02_spring.py  →  ch02_spring.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

K, C, DT = 120, 4, 1 / 30                    # 용수철 세기, 출렁임 깎기, 한 장면 = 1/30초

def simulate(sy=0.7, k=K, c=C, seconds=3):
    sv, T, S = 0.0, [0.0], [sy]
    for n in range(int(seconds / DT)):
        a = -k * (sy - 1) - c * sv
        sv += a * DT                          # 속도 먼저
        sy += sv * DT                         # 그다음 키
        T.append((n + 1) * DT); S.append(sy)
    return np.array(T), np.array(S)

a0 = -K * (0.7 - 1) - C * 0
print("키 0.7로 눌린 순간 가속도 =", round(a0, 1))
print("한 장면 뒤 속도 =", round(a0 * DT, 3), " 키 =", round(0.7 + a0 * DT * DT, 3))
print("한 번 떨리는 시간 = 2π ÷ √k =", round(2 * np.pi / np.sqrt(K), 3), "초")
print("1초 뒤 남는 떨림 폭 = e^(−c/2 × 1) =", round(np.exp(-C / 2), 3))
T, S = simulate()
print("1초 뒤 키 =", round(S[30], 3), " 3초 뒤 키 =", round(S[-1], 3))

fig, ax = plt.subplots(figsize=(9, 3.8), dpi=110)
for (k, c, col, lab) in ((K, C, "#2f7fb8", "k=120, c=4 (default)"), (K, 0, "#e2577f", "c=0: never settles"), (30, C, "#e0952f", "k=30: soft and slow")):
    t, s = simulate(k=k, c=c); ax.plot(t, s, color=col, label=lab)
ax.axhline(1, color="#999", lw=.8); ax.set_xlabel("Time (s)"); ax.set_ylabel("Height scale"); ax.set_title("Pressed to 0.7, then let go")
ax.legend(); ax.grid(alpha=.3); plt.tight_layout(); plt.savefig("ch02_spring.png")
