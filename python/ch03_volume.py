# 3장 부피 지키기 — 키가 sy배가 되면 옆 두 방향은 1 ÷ √sy 배
# 실행: python ch03_volume.py  →  ch03_volume.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

def keep(sy, sh=1.0):
    q = 1 / np.sqrt(sy * sh)
    return sh * q, q                          # (앞뒤 배율, 옆 배율)

for sy in (0.64, 0.5, 1.44):
    a, b = keep(sy)
    print(f"키 {sy} → 옆 배율 {a:.3f}, 부피 = {a:.3f} × {b:.3f} × {sy} = {a * b * sy:.3f}")
print("부피 지키기를 끄면 키 0.64일 때 부피 =", 1 * 1 * 0.64)
a, b = keep(1.0, 1.1)
print("기어가며 앞뒤로 1.1배 늘면 → 앞뒤", round(a, 3), "옆", round(b, 3))

sy = np.linspace(0.35, 1.8, 100)
fig, (p1, p2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
p1.plot(sy, 1 / np.sqrt(sy), color="#2f7fb8", label="width = 1/sqrt(height)")
p1.plot(sy, np.ones_like(sy), "--", color="#e2577f", label="volume keeping OFF")
p1.set_xlabel("Height scale"); p1.set_ylabel("Width scale"); p1.legend(); p1.grid(alpha=.3); p1.set_title("Squash -> spread")
for s, col in ((1.0, "#999"), (0.64, "#2f7fb8"), (1.44, "#e0952f")):
    w = 1 / np.sqrt(s); t = np.linspace(0, np.pi, 80)
    p2.plot(np.cos(t) * w * 1.15, np.sin(t) * s * 0.9, color=col, label=f"height {s}, width {w:.2f}")
p2.set_aspect("equal"); p2.legend(fontsize=8); p2.set_title("Same amount of jelly"); p2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch03_volume.png")
