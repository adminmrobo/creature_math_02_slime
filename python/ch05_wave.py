# 5장 꿈틀꿈틀 기어가기 — 진행파 A × sin(k × s − ω × t), 속도 = 보폭 ÷ 한 걸음 시간
# 실행: python ch05_wave.py  →  ch05_wave.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

A, K, T_STEP, STRIDE = 0.06, 3, 1.2, 0.25
W = 2 * np.pi / T_STEP                       # ω: 1초에 도는 각도

print("ω = 2π ÷ 1.2 =", round(W, 3))
print("물결이 앞으로 가는 빠르기 = ω ÷ k =", round(W / K, 3))
s, t = 0.5, 0.1
print(f"s={s}, t={t}: 각도 = {K}×{s} − {W:.3f}×{t} = {K * s - W * t:.3f},  물결 = 0.06 × sin(...) = {A * np.sin(K * s - W * t):.4f}")
print("기어가는 속도 = 0.25 ÷ 1.2 =", round(STRIDE / T_STEP, 3), " → 10초에", round(10 * STRIDE / T_STEP, 2))

ss = np.linspace(-1.15, 1.15, 200)
fig, (p1, p2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
for tt, col in ((0, "#2f7fb8"), (0.2, "#e0952f"), (0.4, "#e2577f")):
    p1.plot(ss, A * np.sin(K * ss - W * tt), color=col, label=f"t = {tt} s")
p1.set_xlabel("Position along the body (back -> front)"); p1.set_title("The ripple moves forward"); p1.legend(); p1.grid(alpha=.3)
tt = np.linspace(0, 6, 400); ph = (tt / T_STEP) % 1
speed = STRIDE / T_STEP * (1 - np.cos(2 * np.pi * ph))
pos = np.cumsum(speed) * (tt[1] - tt[0])
p2.plot(tt, pos, color="#2f7fb8", label="position (steps)"); p2.plot(tt, STRIDE / T_STEP * tt, "--", color="#999", label="average 0.208 per s")
p2.set_xlabel("Time (s)"); p2.set_title("Crawling: one stride every 1.2 s"); p2.legend(); p2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch05_wave.png")
