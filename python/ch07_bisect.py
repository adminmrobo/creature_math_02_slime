# 7장 겉면 찾기 — 이분법: f(r) = 1 인 r을 반씩 좁혀 찾기
# 실행: python ch07_bisect.py  →  ch07_bisect.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

D = 3.2                                       # 이웃 슬라임(R=1)까지 거리
def f(r):                                     # 내 기운 + 이웃 기운 (이웃 쪽으로 r만큼 나아간 곳)
    return 1 / r ** 2 + 1 / (D - r) ** 2

lo, hi = 0.5, 1.6
rows = []
for k in range(8):
    m = (lo + hi) / 2
    inside = f(m) >= 1
    rows.append((k + 1, lo, hi, m, f(m)))
    print(f"{k + 1}번째: [{lo:.4f}, {hi:.4f}] 가운데 {m:.4f}, f = {f(m):.4f} → {'아직 몸 안, 바깥쪽 반' if inside else '몸 밖, 안쪽 반'}")
    if inside: lo = m
    else: hi = m
print("찾은 겉면 r =", round((lo + hi) / 2, 4), " 남은 구간 길이 =", round(hi - lo, 4), "= 1.1 ÷ 256")
print("이웃이 없을 때 겉면은 r = 1 → 이웃 쪽으로", round(((lo + hi) / 2 - 1) * 100, 1), "% 부풀었음")

r = np.linspace(0.6, 1.6, 200)
fig, (p1, p2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
p1.plot(r, f(r), color="#2f7fb8"); p1.axhline(1, color="#e2577f", ls="--", label="f = 1 (surface)")
for k, lo_, hi_, m, fm in rows[:5]:
    p1.plot([lo_, hi_], [3.2 - 0.25 * k] * 2, color="#e0952f", lw=3)
p1.set_ylim(0, 3.5); p1.set_xlabel("r (distance from center)"); p1.set_title("Halve the bracket each step"); p1.legend(); p1.grid(alpha=.3)
p2.semilogy(range(0, 13), [1.1 / 2 ** k for k in range(13)], "o-", color="#2f7fb8")
p2.set_xlabel("Steps"); p2.set_ylabel("Bracket width"); p2.set_title("8 steps -> 1/256"); p2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch07_bisect.png")
