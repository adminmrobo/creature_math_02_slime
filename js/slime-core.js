// slime-core.js — 슬라임 엔진 (계산만 하고 그리지는 않는다)
// creature_math_02_slime · 글 안상선 ((주)M-Robo)
//
// 이 파일 하나에 슬라임을 움직이는 수학이 모두 들어 있다.
//   1장 구면좌표      : dirPoint()      — 각도 두 개로 둥근 몸 위 점 자리 정하기
//   2장 감쇠 용수철   : springStep()    — 눌리면 되밀고, 출렁이다 멈춤
//   3장 부피 지키기   : keepVolume()    — 키가 줄면 옆으로 퍼짐 (폭 = 1 ÷ √키)
//   4장 중력과 튀기   : Slime.step()    — 떨어지고, 바닥에서 0.6배 속도로 튀어 오름
//   5장 진행파        : ripple()        — 몸을 타고 앞으로 흐르는 물결, 기어가기
//   6장 메타볼        : field()         — 가까운 두 슬라임이 하나로 합쳐짐
//   7장 이분법        : bisect()        — 합쳐진 몸의 겉면을 반씩 좁혀 찾기

export const DEFAULTS = {
  rings: 24, around: 96,                   // 1장: 위에서 아래 24줄 × 둘레 96개 = 2,304개
  stiff: 120, damp: 4,                     // 2장: 용수철 세기 k, 출렁임을 깎는 c
  volume: 1,                               // 3장: 1 = 부피 지키기 켜기, 0 = 끄기
  gravity: 9.8, bounce: 0.6, hop: 4.4, hopEvery: 2.6, // 4장: 중력, 반발 계수, 뛰는 속도, 뛰는 간격(초)
  wave: 0.06, waveK: 3, crawlT: 1.2, stride: 0.25,    // 5장: 물결 높이, 물결 촘촘함, 한 걸음 시간(초), 보폭
  merge: 1, mergeIso: 1,                   // 6장: 1 = 합쳐지기 켜기, 겉면 기준값 1
  steps: 8,                                // 7장: 이분법 반복 횟수
  glow: 0.35,
};

const FPS = 30;
// 몸 모양: 아래쪽은 납작(바닥에 퍼진 젤리), 위쪽은 둥근 지붕
export const SHAPE = { wide: 1.15, top: 0.9, base: 0.35 };

// 글자 모양 번호 (그리기 쪽 글자판과 같은 순서)
// 0~9: 숫자(겉면), 10~23: 자음 ㄱ~ㅎ(심, 눈은 ㅇ), 24~31: 모음(바닥 테두리)
export const GLYPHS = '0123456789ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅑㅓㅕㅗㅛㅜㅠ';
export const KIND = { SKIN: 0, CORE: 1, EYE: 2, FOOT: 3 };

export function rng(seed) {             // 같은 씨앗이면 늘 같은 난수 (영상 재현용)
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ── 1장. 구면좌표: (줄 i, 자리 j) → 둥근 몸 위 방향 하나 ───────────────
// θ = π × i ÷ (줄 수 + 1)  : 꼭대기에서 내려온 각도 (꼭대기·바닥 한가운데는 뺌)
// φ = 2π × j ÷ 둘레 개수   : 둘레를 돈 각도
export function dirPoint(i, j, rings, around, out = [0, 0, 0]) {
  const th = Math.PI * i / (rings + 1), ph = 2 * Math.PI * j / around;
  out[0] = Math.sin(th) * Math.cos(ph);
  out[1] = Math.cos(th);
  out[2] = Math.sin(th) * Math.sin(ph);
  return out;
}

// ── 2장. 감쇠 용수철: 눌린 정도 x = 키 − 1 ─────────────────────────────
// 가속도 a = −k × x − c × 속도   (후크의 법칙 + 출렁임 깎기)
export function springStep(sy, sv, k, c, dt) {
  const a = -k * (sy - 1) - c * sv;
  sv += a * dt;                          // 속도 먼저, 그다음 위치 (반암시적 오일러: 오래 돌려도 안 터짐)
  sy += sv * dt;
  return [sy, sv];
}

// ── 3장. 부피 지키기: 가로 × 세로 × 키 = 1 ───────────────────────────
// 키가 sy배가 되면, 옆 두 방향은 1 ÷ √sy 배씩 → (1/√sy)² × sy = 1
// 기어갈 때 앞뒤로 sh배 늘면 옆은 다시 1 ÷ √sh 배
export function keepVolume(sy, sh = 1, on = 1) {
  if (!on) return [sh, 1];
  const q = 1 / Math.sqrt(sy * sh);
  return [sh * q, q];                    // [앞뒤 배율, 옆 배율]
}

// ── 4장. 바닥에서 튀기: 튈 때마다 속도 × e, 높이 × e² ─────────────────
export function bounceHeights(h0, e, n) {
  const out = [h0];
  for (let k = 0; k < n; k++) out.push(out[out.length - 1] * e * e);
  return out;
}

// ── 5장. 진행파: 물결 = A × sin(k × s − ω × t) ─────────────────────────
// s: 몸 위에서 앞쪽으로 간 거리, ω = 2π ÷ 한 걸음 시간
export function ripple(s, t, p) {
  return p.wave * Math.sin(p.waveK * s - 2 * Math.PI * t / p.crawlT);
}
// 기어가기: 한 걸음(crawlT초)마다 보폭만큼 → 속도 = 보폭 ÷ 한 걸음 시간
export function crawlSpeed(phase, p) {
  return (p.stride / p.crawlT) * (1 - Math.cos(2 * Math.PI * phase));   // 평균하면 보폭 ÷ 시간
}

// ── 6장. 메타볼: 슬라임마다 R² ÷ 거리² 만큼 '젤리 기운'을 내뿜고, 합이 1 이상이면 몸 안 ──
// 같은 크기 둘이 거리 d만큼 떨어지면 한가운데 기운 = 2 × R² ÷ (d/2)² = 8R²/d²
// → d ≤ 2√2 R ≈ 2.83R 이면 한가운데도 1 이상 → 둘이 이어짐
export function field(px, py, pz, blobs) {
  let f = 0;
  for (let i = 0; i < blobs.length; i++) {
    const b = blobs[i], dx = px - b[0], dy = py - b[1], dz = pz - b[2], d2 = dx * dx + dy * dy + dz * dz + 1e-6, R = b[3];
    if (d2 >= 5.76 * R * R) continue;                          // 2.4R 밖은 0 (멀리 있는 이웃 때문에 몸 전체가 부풀지 않게)
    const w = d2 <= 1.96 * R * R ? 1 : (2.4 * R - Math.sqrt(d2)) / R;   // 1.4R ~ 2.4R 사이에서 서서히 0으로
    f += (R * R / d2) * w;
  }
  return f;
}

// ── 7장. 이분법: f(r) = 1 이 되는 r을 반씩 좁혀 찾기 ───────────────────
// [lo, hi] 사이에 답이 있으면, 가운데를 재서 답이 있는 쪽 절반만 남긴다.
// steps번 하면 구간 길이가 (1/2)^steps 배 → 8번이면 1/256
export function bisect(f, lo, hi, steps) {
  for (let k = 0; k < steps; k++) {
    const mid = (lo + hi) / 2;
    if (f(mid) >= 1) lo = mid; else hi = mid;          // 아직 몸 안(≥1)이면 더 바깥으로
  }
  return (lo + hi) / 2;
}

const PALETTE = [[0.45, 1.0, 0.78], [0.45, 0.9, 1.0], [0.75, 1.0, 0.45], [0.8, 0.62, 1.0], [1.0, 0.72, 0.55], [1.0, 0.6, 0.8]];

export class Slime {
  constructor(p, opt = {}) {
    const r = rng(opt.seed ?? 7);
    this.p = p;
    this.R = opt.R ?? 1;
    this.pos = opt.pos ? [...opt.pos] : [0, this.R * SHAPE.base, 0];
    this.vel = [0, 0, 0];
    this.sy = 1; this.sv = 0;                     // 2장: 키 배율과 그 속도
    this.heading = opt.heading ?? r() * Math.PI * 2;
    this.turn = 0;
    this.phase = r();                             // 5장: 걸음 위상(0~1)
    this.timer = opt.timer ?? (0.6 + r() * p.hopEvery);   // 4장: 다음 뜀까지 남은 시간
    this.hopJit = 0.75 + r() * 0.5;
    this.ground = true;
    this.t = 0;
    this.rand = r;
    this.col = opt.color ?? PALETTE[(opt.idx ?? 0) % PALETTE.length];
    this.main = (opt.idx ?? 0) === 0;
    this.lastImpact = 0;
    this.build();
  }

  build() {
    const p = this.p, M = this.main ? 140 : 70;
    // 작은 슬라임은 점을 덜 찍음 (40마리일 때 계산 절약)
    const rings = this.main ? p.rings : Math.max(8, Math.round(p.rings * 0.7)), around = this.main ? p.around : Math.max(16, Math.round(p.around * 0.7));
    this.rings = rings; this.around = around;
    const N = rings * around;
    this.nSkin = N; this.nCore = M; this.count = N + M;
    this.dirs = new Float32Array(N * 3);
    const kind = [], glyph = [], col = [], size = [];
    const o = [0, 0, 0];
    // 눈: 앞쪽(x+) 위로 비스듬한 두 방향
    const eyes = [[0.80, 0.42, 0.42], [0.80, 0.42, -0.42]].map(v => { const L = Math.hypot(...v); return v.map(x => x / L); });
    for (let i = 1; i <= rings; i++) for (let j = 0; j < around; j++) {
      const k = (i - 1) * around + j;
      dirPoint(i, j, rings, around, o);
      this.dirs.set(o, k * 3);
      const isEye = eyes.some(e => e[0] * o[0] + e[1] * o[1] + e[2] * o[2] > 0.988);
      const isFoot = o[1] < -0.2;                   // 바닥에 깔린 아랫면
      kind.push(isEye ? KIND.EYE : isFoot ? KIND.FOOT : KIND.SKIN);
      glyph.push(isEye ? 17 : isFoot ? 24 + (j % 8) : (i * 7 + j * 3) % 10);
      const c = isEye ? [1, 1, 1] : this.col;
      col.push(...c);
      size.push(isEye ? 0.12 : 0.105);
    }
    // 심: 몸 안에 떠 있는 작은 공 (자음 글자)
    const r = rng(99);
    this.coreDirs = new Float32Array(M * 3);
    for (let m = 0; m < M; m++) {
      const u = r() * 2 - 1, a = r() * Math.PI * 2, s = Math.sqrt(1 - u * u), rr = Math.cbrt(r());
      this.coreDirs.set([s * Math.cos(a) * rr, u * rr, s * Math.sin(a) * rr], m * 3);
      kind.push(KIND.CORE); glyph.push(10 + (m % 14));
      col.push(this.col[0] * 0.35, this.col[1] * 0.75, this.col[2] * 0.8); size.push(0.12);
    }
    this.kind = Float32Array.from(kind); this.glyph = Float32Array.from(glyph);
    this.color = Float32Array.from(col); this.size = Float32Array.from(size.map(x => x * this.R));
  }

  // 1/30초 한 번
  step(dt, arena = 0) {
    const p = this.p;
    this.t += dt;
    // 2장: 키 배율은 용수철처럼 1로 돌아가려 함
    [this.sy, this.sv] = springStep(this.sy, this.sv, p.stiff, p.damp, dt);
    if (this.sy < 0.35) { this.sy = 0.35; this.sv = Math.max(0, this.sv); }
    if (this.sy > 1.8) { this.sy = 1.8; this.sv = Math.min(0, this.sv); }
    // 4장: 중력
    this.vel[1] -= p.gravity * dt;
    // 5장: 바닥에 있을 때만 기어감
    let speed = 0;
    if (this.ground) {
      this.phase = (this.phase + dt / p.crawlT) % 1;
      speed = crawlSpeed(this.phase, p) * this.R;
      this.timer -= dt;
      if (p.hop > 0 && this.timer <= 0) {           // 뛰기: 먼저 살짝 웅크렸다가 위로
        this.vel[1] = p.hop * Math.sqrt(this.R);
        this.sv += 2.5;                               // 뛰어오를 때 키가 늘어남
        this.ground = false;
        this.timer = p.hopEvery * this.hopJit;
      }
    } else speed = 0.5 * (p.stride / p.crawlT) * this.R;   // 공중에서는 뛸 때의 앞 속도 유지
    // 방향: 천천히 휘어 돌기, 울타리 안쪽으로
    this.turn += (this.rand() - 0.5) * 0.25; this.turn *= 0.97;
    this.heading += this.turn * dt;
    if (arena > 0) {
      const d = Math.hypot(this.pos[0], this.pos[2]);
      if (d > arena) {
        const want = Math.atan2(-this.pos[2], -this.pos[0]);
        let diff = ((want - this.heading + Math.PI * 3) % (Math.PI * 2)) - Math.PI;
        this.heading += diff * 0.08;
      }
    }
    const hx = Math.cos(this.heading), hz = Math.sin(this.heading);
    this.pos[0] += (hx * speed + this.vel[0]) * dt;
    this.pos[2] += (hz * speed + this.vel[2]) * dt;
    this.vel[0] *= 0.9; this.vel[2] *= 0.9;
    this.pos[1] += this.vel[1] * dt;
    // 4장: 바닥 — 아랫면(중심 − R × 키)이 0보다 내려가면 튀어 오름
    const bottom = this.pos[1] - this.R * this.sy * SHAPE.base;
    if (bottom <= 0) {
      this.pos[1] = this.R * this.sy * SHAPE.base;
      if (this.vel[1] < -0.6) {
        this.lastImpact = this.vel[1];
        this.sv += this.vel[1] * 0.9;                 // 부딪힌 속도만큼 납작해짐 (2장 용수철로 이어짐)
        this.vel[1] = -p.bounce * this.vel[1];        // 속도 × e
        this.ground = false;
      } else { this.vel[1] = 0; this.ground = true; }
    } else if (this.ground && bottom > 0.02) this.ground = false;
  }

  // 겉면 점을 계산해 넣는다. others = 근처 슬라임 [x, y, z, R] 목록 (6·7장)
  write(pos, nrm, off, others = [], hide = null) {
    const p = this.p, R = this.R, c = this.pos;
    const sh = 1 + (this.ground ? 0.1 * Math.sin(2 * Math.PI * this.phase) : 0);   // 5장: 기어갈 때 앞뒤로 늘고 줄기
    const [ax, bz] = keepVolume(this.sy, sh, p.volume);                           // 3장
    const hx = Math.cos(this.heading), hz = Math.sin(this.heading);
    const near = p.merge ? others : [];
    const steps = p.steps;
    for (let k = 0; k < this.nSkin; k++) {
      const dx = this.dirs[k * 3], dy = this.dirs[k * 3 + 1], dz = this.dirs[k * 3 + 2];
      // 몸 기준 방향(dx: 앞, dz: 옆) → 바깥 세상 방향
      let lx = dx * ax * R * SHAPE.wide, ly = dy * (dy > 0 ? SHAPE.top : SHAPE.base) * this.sy * R, lz = dz * bz * R * SHAPE.wide;
      const s = dx * R;                                       // 몸 위에서 앞쪽으로 간 거리
      const w = 1 + ripple(s, this.t, p) * Math.max(0, dy + 0.3);   // 5장: 위쪽에만 물결
      lx *= w; ly *= w; lz *= w;
      let wx = c[0] + lx * hx - lz * hz, wy = c[1] + ly, wz = c[2] + lx * hz + lz * hx;
      let hid = 0;
      if (near.length) {
        // 6·7장: 이 방향으로 나아가며 '내 기운 + 이웃 기운 = 1'인 곳을 이분법으로 찾음
        const r0 = Math.hypot(lx, ly, lz), ux = (wx - c[0]) / r0, uy = (wy - c[1]) / r0, uz = (wz - c[2]) / r0;
        if (field(wx, wy, wz, near) > 0.05) {
          const f = r => (r0 * r0) / (r * r) + field(c[0] + ux * r, c[1] + uy * r, c[2] + uz * r, near);
          // 먼저 0.15씩 성큼성큼 나가며 처음으로 몸 밖(f < 1)이 되는 칸을 찾고, 그 칸 안에서만 이분법
          let lo = r0, hi = 0;
          for (let r = r0 * 1.15; r <= r0 * 1.61; r += r0 * 0.15) { if (f(r) < 1) { hi = r; break; } lo = r; }
          if (!hi) hid = 1;                                   // 1.6배까지 계속 몸 안 = 이웃 몸속에 묻힌 점 → 그리지 않음
          else {
            const r = bisect(f, lo, hi, steps);
            wx = c[0] + ux * r; wy = c[1] + uy * r; wz = c[2] + uz * r;
          }
        }
      }
      if (wy < 0.0) wy = 0.0;                                 // 바닥에 닿은 아랫면은 납작하게
      if (hide) hide[off + k] = hid;
      pos[(off + k) * 3] = wx; pos[(off + k) * 3 + 1] = wy; pos[(off + k) * 3 + 2] = wz;
      nrm[(off + k) * 3] = dx * hx - dz * hz; nrm[(off + k) * 3 + 1] = dy; nrm[(off + k) * 3 + 2] = dx * hz + dz * hx;
    }
    // 심: 몸 가운데에서 천천히 돌며 몸이 눌리면 같이 눌림
    const rot = this.t * 0.6, cr = Math.cos(rot), sr = Math.sin(rot), cs = 0.3 * R;
    for (let m = 0; m < this.nCore; m++) {
      const x = this.coreDirs[m * 3], y = this.coreDirs[m * 3 + 1], z = this.coreDirs[m * 3 + 2];
      const q = off + this.nSkin + m;
      pos[q * 3] = c[0] + (x * cr - z * sr) * cs * ax;
      pos[q * 3 + 1] = c[1] + 0.32 * R * this.sy + y * cs * this.sy;
      pos[q * 3 + 2] = c[2] + (x * sr + z * cr) * cs * bz;
      nrm[q * 3] = 0; nrm[q * 3 + 1] = 1; nrm[q * 3 + 2] = 0;
    }
  }
}

export class Swarm {
  constructor(n = 1, params = {}) {
    this.p = { ...DEFAULTS, ...params };
    this.setCount(n);
  }
  setCount(n) {
    const p = this.p, r = rng(2026 + n);
    this.n = n;
    this.arena = n === 1 ? 0 : 1.4 * Math.sqrt(n) + 1.5;
    this.slimes = [];
    for (let i = 0; i < n; i++) {
      const R = i === 0 ? 1 : 0.45 + r() * 0.55;
      const a = r() * Math.PI * 2, d = i === 0 ? 0 : Math.sqrt(r()) * this.arena;
      this.slimes.push(new Slime(p, { R, idx: i, seed: 11 + i * 17, pos: [Math.cos(a) * d, R * SHAPE.base, Math.sin(a) * d], heading: i === 0 ? 0 : undefined }));
    }
    if (n === 2) {                                     // 2마리: 마주 보고 다가가며 합쳐지는 모습을 보여 줌 (6장)
      const b = this.slimes[1]; b.R = 0.85; b.build(); b.pos = [3.4, b.R * SHAPE.base, 0]; b.heading = Math.PI; this.slimes[0].heading = 0;
      this.arena = 2.2;
    }
    this.main = this.slimes[0];
    this.count = this.slimes.reduce((s, x) => s + x.count, 0);
    this.position = new Float32Array(this.count * 3);
    this.normal = new Float32Array(this.count * 3);
    this.color = new Float32Array(this.count * 3);
    this.size = new Float32Array(this.count);
    this.glyph = new Float32Array(this.count);
    this.kind = new Float32Array(this.count);
    this.hide = new Float32Array(this.count);
    let o = 0;
    for (const s of this.slimes) {
      this.color.set(s.color, o * 3); this.size.set(s.size, o); this.glyph.set(s.glyph, o); this.kind.set(s.kind, o);
      o += s.count;
    }
    this.t = 0;
    this.write();
  }
  rebuild() { this.setCount(this.n); }
  step(dt = 1 / FPS) {
    this.t += dt;
    const S = this.slimes;
    for (const s of S) s.step(dt, this.arena);
    // 너무 겹치지 않게 살짝 밀어냄 (합쳐지는 모습은 보이되, 한 몸으로 겹쳐 버리지는 않게)
    for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) {
      const a = S[i], b = S[j];
      if (a.off || b.off) continue;
      const dx = b.pos[0] - a.pos[0];
      const dz = b.pos[2] - a.pos[2], d = Math.hypot(dx, dz) || 1e-3;
      const min = 1.15 * (a.R + b.R);
      if (d < min) {
        const push = (min - d) * 0.06 / d;
        a.pos[0] -= dx * push; a.pos[2] -= dz * push; b.pos[0] += dx * push; b.pos[2] += dz * push;
      }
    }
    this.write();
  }
  write() {
    const S = this.slimes;
    let o = 0;
    for (const s of S) {
      const others = [];
      for (const q of S) if (q !== s && !q.off && !s.off) {          // off = 영상에서 아직 숨긴 슬라임
        const d = Math.hypot(q.pos[0] - s.pos[0], q.pos[1] - s.pos[1], q.pos[2] - s.pos[2]);
        if (d < 2.4 * q.R + 1.6 * s.R) others.push([q.pos[0], q.pos[1] + 0.25 * q.R, q.pos[2], q.R]);
      }
      s.write(this.position, this.normal, o, others, this.hide);
      o += s.count;
    }
  }
}
