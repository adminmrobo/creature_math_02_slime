# -*- coding: utf-8 -*-
"""AI가 만든 코드 검사기 — 장 페이지의 프롬프트로 AI가 만든 코드를 실행해, 출력 숫자가 기준값과 맞는지 확인합니다.

사용법:
    python check_ai.py ch03 ai_pulse.py

- AI 코드를 따로 만든 빈 폴더에서 실행하고(최대 120초), 화면에 찍힌 숫자를 모읍니다.
- 기준값(이 저장소의 python/ch0N_*.py가 낸 값)이 출력에 있는지 허용 오차 안에서 찾습니다.
- '흔한 실수 신호'에 해당하는 숫자가 보이면 따로 알려 줍니다.
- 결과는 판정을 돕는 참고입니다. 출력 형식이 다르면 숫자를 못 찾을 수 있으니, 이상하면 출력을 직접 읽어 보세요.
"""
import os, re, shutil, subprocess, sys, tempfile

# 장별 기준값: (설명, 값, 허용 오차)
EXPECT = {
    "ch01": [("점 개수", 2304, 0), ("6번째 줄 방향 y", 0.729, 0.002), ("6번째 줄 방향 z", 0.685, 0.002), ("모양 입힌 z", 0.787, 0.002)],
    "ch02": [("눌린 순간 가속도", 36.0, 0.05), ("한 장면 뒤 속도", 1.2, 0.002), ("한 장면 뒤 키", 0.74, 0.002), ("떨리는 시간", 0.574, 0.002), ("1초 뒤 남는 폭", 0.135, 0.002)],
    "ch03": [("키 0.64 옆 배율", 1.25, 0.002), ("키 0.5 옆 배율", 1.414, 0.002), ("키 1.44 옆 배율", 0.833, 0.002), ("부피", 1.0, 0.002), ("기어갈 때 옆", 0.953, 0.002)],
    "ch04": [("최고 높이", 0.988, 0.002), ("두 번째 높이", 0.356, 0.002), ("세 번째 높이", 0.128, 0.002), ("첫 비행 시간", 0.898, 0.002), ("전체 튀기 시간", 2.24, 0.01)],
    "ch05": [("ω", 5.236, 0.002), ("물결 빠르기", 1.745, 0.002), ("물결 값", 0.0497, 0.0005), ("기어가는 속도", 0.208, 0.002), ("10초 거리", 2.08, 0.01)],
    "ch06": [("거리 3 가운데 기운", 0.889, 0.002), ("거리 2.5 가운데 기운", 1.28, 0.002), ("이어지는 거리", 2.828, 0.002)],
    "ch07": [("1번째 가운데", 1.05, 0.0005), ("찾은 겉면", 1.1467, 0.0005), ("남은 구간", 0.0043, 0.0002), ("부푼 비율 %", 14.7, 0.1)],
}
# 흔한 실수 신호: (설명, 판정 함수(숫자 목록) → 참이면 경고)
FLAGS = {
    "ch01": [("점 개수가 2,400(꼭대기·바닥 포함 25줄)이나 2,496으로 나옴 → θ에 0을 넣었는지 확인", lambda xs: any(x in (2400, 2496) for x in xs))],
    "ch02": [("한 장면 뒤 속도가 36 → 1/30을 곱하지 않았을 수 있음", lambda xs: xs.count(36) >= 2 or (any(abs(x - 36) < 0.05 for x in xs) and not any(abs(x - 1.2) < 0.002 for x in xs)))],
    "ch03": [("옆 배율이 1.5625 → 루트를 빼먹었을 수 있음", lambda xs: any(abs(x - 1.5625) < 0.002 for x in xs))],
    "ch04": [("두 번째 높이가 0.593 → 높이에 e를 한 번만 곱했을 수 있음(맞는 값은 e²배)", lambda xs: any(abs(x - 0.593) < 0.002 for x in xs))],
    "ch05": [("ω가 0.833 → 2π를 곱하지 않았을 수 있음", lambda xs: any(abs(x - 0.833) < 0.002 for x in xs))],
    "ch06": [("이어지는 거리가 4.0 → 거리를 제곱하지 않았을 수 있음", lambda xs: any(abs(x - 4.0) < 0.002 for x in xs) and not any(abs(x - 2.828) < 0.002 for x in xs))],
    "ch07": [("찾은 겉면이 0.5 근처 → 판정 방향(lo/hi)이 거꾸로일 수 있음", lambda xs: any(0.49 < x < 0.52 for x in xs) and not any(abs(x - 1.1467) < 0.0005 for x in xs))],
}

def numbers(text):
    return [float(m) for m in re.findall(r"-?\d+(?:\.\d+)?", text.replace(",", ""))]

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in EXPECT:
        print(__doc__); print("장 이름:", ", ".join(EXPECT)); sys.exit(1)
    ch, code = sys.argv[1], os.path.abspath(sys.argv[2])
    d = tempfile.mkdtemp(); shutil.copy(code, d)
    try:
        r = subprocess.run([sys.executable, os.path.basename(code)], cwd=d, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        print("✗ 120초 안에 끝나지 않았습니다. 그래프 창(plt.show)을 띄우는 코드라면 닫거나 저장만 하게 바꿔 보세요."); sys.exit(2)
    out = r.stdout
    print("── AI 코드 출력 ──────────────"); print(out.strip() or "(출력 없음)")
    if r.returncode:
        print("── 오류 ──"); print(r.stderr.strip()[-800:])
    xs = numbers(out)
    print("── 기준값 대조 ──────────────")
    ok = 0
    for label, val, tol in EXPECT[ch]:
        hit = any(abs(x - val) <= tol + 1e-12 for x in xs)
        ok += hit
        print(f"{'✓' if hit else '✗'} {label}: 기준 {val}" + ("" if hit else "  ← 출력에서 찾지 못함"))
    for label, f in FLAGS.get(ch, []):
        if f(xs): print("⚠", label)
    print(f"── {ok}/{len(EXPECT[ch])} 일치 ──")
    print("숫자가 다르면 장 페이지의 'AI 판단 코너'에서 무엇을 빼먹었는지 찾아보세요.")

if __name__ == "__main__":
    main()
