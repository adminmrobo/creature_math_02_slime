# 6장 합쳐지기 — 메타볼: 슬라임마다 R² ÷ 거리² 만큼의 '젤리 기운', 합이 1 이상이면 몸 안
# 실행: python ch06_metaball.py  →  ch06_metaball.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

R = 1.0
def mid(d):                                   # 두 슬라임 한가운데의 기운
    return 2 * R * R / (d / 2) ** 2
for d in (3.0, 2.83, 2.5):
    f = mid(d)
    print(f"거리 {d}: 한가운데 기운 = 8 ÷ {d}² = {f:.3f} → {'이어짐' if f >= 1 else '떨어져 있음'}")
print("이어지는 거리 = 2√2 × R =", round(2 * np.sqrt(2) * R, 3))

xs, ys = np.meshgrid(np.linspace(-3, 3, 300), np.linspace(-2, 2, 200))
fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.2), dpi=110)
for a, d in zip(axs, (3.4, 2.83, 2.2)):
    F = R * R / ((xs + d / 2) ** 2 + ys ** 2 + 1e-9) + R * R / ((xs - d / 2) ** 2 + ys ** 2 + 1e-9)
    a.contourf(xs, ys, F >= 1, levels=[0.5, 1.5], colors=["#7be0c4"])
    a.contour(xs, ys, F, levels=[1], colors=["#1f6f6a"])
    a.set_title(f"distance {d}"); a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([])
plt.suptitle("Field >= 1 is inside the slime"); plt.tight_layout(); plt.savefig("ch06_metaball.png")
