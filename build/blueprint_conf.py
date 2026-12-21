# -*- coding: utf-8 -*-
"""슬라임 봇 설계도 설정(공통 틀 build/blueprint.py가 읽음). 부품 k번 = k장."""
import math
from blueprint import INK, LINE, AMB, COR, LIL, GRN, CYN, BG, arrow, dim, rep

CONF = dict(
    creature="슬라임 봇", code="SB-02", view="측면도", scale="1 : 8 (놀이용 값)", date="2026-12-21",
    designer="haru", reviewer="doctor", helper="bot",
    note="하루가 그린 측면도입니다. 숫자는 놀이터와 같은 값입니다. 부품 번호를 누르면 아래 원리 카드로, 카드를 누르면 그 장으로 갑니다.",
    parts=[
        ("몸통 점 2,304개", "x = sin θ cos φ,  y = cos θ", "두 각도로 점 하나의 자리를 정함", "sphere", (330, 330)),
        ("탱탱 용수철", "a = −k(키 − 1) − c × 속도", "눌리면 되돌아가며 출렁이다 멈춤", "spring", (420, 395)),
        ("부피 지키기", "옆 배율 = 1 ÷ √키", "키가 줄면 옆으로 퍼져 양이 그대로", "squash", (590, 410)),
        ("튀기 바닥", "튄 속도 = 0.6 × 부딪힌 속도", "튈 때마다 높이가 0.36배", "bounce", (214, 470)),
        ("꿈틀 물결", "물결 = A sin(ks − ωt)", "물결이 뒤에서 앞으로 흐름", "wave", (470, 232)),
        ("합쳐지기 다리", "기운 f = Σ R² ÷ 거리²", "기운을 더해 1이 넘으면 몸 안", "metaball", (668, 446)),
        ("겉면 찾기", "m = (안 + 밖) ÷ 2", "반씩 좁혀 f = 1인 곳을 찾음", "bisect", (545, 300)),
    ],
)

def drawing():
    cx, base = 420, 470
    body = f"M{cx - 165} {base} C{cx - 175} 330 {cx - 110} 225 {cx} 222 C{cx + 110} 225 {cx + 175} 330 {cx + 165} {base} Z"
    rows = ""
    for k, (y, w) in enumerate(((260, 95), (300, 135), (345, 155), (395, 163), (440, 165))):
        rows += f'<ellipse cx="{cx}" cy="{y}" rx="{w}" ry="{w * .14:.1f}" fill="none" stroke="{CYN}" stroke-width="2.4" stroke-dasharray="0.1 9" stroke-linecap="round" opacity=".85"/>'
    zz = f"M{cx} 300 " + " ".join(f"l{(-14 if i % 2 else 14)} 10" for i in range(14)) + " l0 10"
    spring = f'<path d="{zz}" fill="none" stroke="{AMB}" stroke-width="2.2" opacity=".9"/>'
    eyes = "".join(f'<circle cx="{cx + dx}" cy="300" r="11" fill="none" stroke="#fff" stroke-width="3.2"/>' for dx in (-55, 55))
    squash = ('<animateTransform attributeName="transform" type="scale" additive="sum" values="1 1;1.13 .79;0.95 1.09;1 1" keyTimes="0;.18;.45;1" '
              f'calcMode="spline" keySplines=".4 0 .6 1;.3 0 .5 1;.3 0 .5 1" {rep("2.4s")}/>')
    blob = (f'<g transform="translate({cx} {base})"><g><g transform="translate({-cx} {-base})">'
            f'<path d="{body}" fill="rgba(159,224,255,.10)" stroke="{INK}" stroke-width="2.4"/>{rows}{spring}{eyes}</g>{squash}</g></g>')
    # 겉면 위 진행파(오른쪽으로 흐르는 물결 띠)
    wpts = " ".join(f"{cx - 120 + i * 4},{232 + (i * 4 - 120) ** 2 / 260 - 6 * math.sin(i * .35):.1f}" for i in range(61))
    wave = (f'<polyline points="{wpts}" fill="none" stroke="{GRN}" stroke-width="2.4" stroke-dasharray="16 10">'
            f'<animate attributeName="stroke-dashoffset" values="0;-52" {rep("1.2s")}/></polyline>')
    # 바닥 + 튀는 공(작은 슬라임 방울)
    ground = f'<line x1="180" y1="{base}" x2="720" y2="{base}" stroke="{INK}" stroke-width="2"/>' + "".join(f'<line x1="{x}" y1="{base}" x2="{x - 10}" y2="{base + 10}" stroke="{LINE}" opacity=".5"/>' for x in range(190, 720, 18))
    bpath = "M196 468 Q204 300 212 468 Q218 380 224 468 Q228 425 232 468"
    bounce = (f'<path d="{bpath}" fill="none" stroke="{LINE}" stroke-dasharray="3 4" opacity=".7"/>'
              f'<circle r="7" fill="{CYN}"><animateMotion {rep("2.6s")} path="{bpath}"/></circle>')
    # 옆으로 퍼짐 화살표
    side = arrow(590, 420, 625, 420, AMB, 2) + arrow(250, 420, 215, 420, AMB, 2)
    # 이웃 슬라임과 합쳐지는 다리(goo 필터)
    merge = (f'<g filter="url(#bpGoo)" fill="rgba(159,224,255,.55)"><ellipse cx="636" cy="454" rx="22" ry="16"/>'
             f'<ellipse cy="450" rx="30" ry="22"><animate attributeName="cx" values="712;668;712" {rep("4s")}/></ellipse></g>')
    # 겉면 이분법 표시: 안(●)·밖(○) 사이를 좁혀 가는 눈금
    bis = (f'<g stroke="{AMB}" stroke-width="2"><line x1="510" y1="318" x2="582" y2="282"/></g>'
           f'<circle cx="510" cy="318" r="4" fill="{AMB}"/><circle cx="582" cy="282" r="4" fill="{BG}" stroke="{AMB}" stroke-width="2"/>'
           f'<circle r="3" fill="#fff"><animate attributeName="cx" values="546;528;537;541;546" {rep("3s")}/><animate attributeName="cy" values="300;309;304.5;302;300" {rep("3s")}/></circle>')
    dims = dim(255, 530, 585, 530, "너비 2.00 (반지름 1)") + dim(612, 222, 612, 400, "키 1.00", 1, 13)
    return blob + wave + ground + bounce + side + merge + bis + dims
