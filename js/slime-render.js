// slime-render.js — 엔진이 계산한 점들을 글자로 그리기 (Three.js)
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { GLYPHS } from './slime-core.js';

const COLS = 8, ROWS = 4, CELL = 64;

function glyphAtlas() {
  const c = document.createElement('canvas');
  c.width = COLS * CELL; c.height = ROWS * CELL;
  const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = "700 50px 'Noto Sans KR','Noto Sans CJK KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif";
  [...GLYPHS].forEach((ch, i) => g.fillText(ch, (i % COLS + 0.5) * CELL, (Math.floor(i / COLS) + 0.54) * CELL));
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
  return t;
}

function labBackground() {
  const c = document.createElement('canvas');
  c.width = 256; c.height = 512;
  const g = c.getContext('2d');
  const grd = g.createLinearGradient(0, 0, 0, 512);
  grd.addColorStop(0, '#0d2a2e'); grd.addColorStop(0.55, '#071719'); grd.addColorStop(1, '#030909');
  g.fillStyle = grd; g.fillRect(0, 0, 256, 512);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace;
  return t;
}

const VERT = /* glsl */`
attribute vec3 aNormal; attribute vec3 aColor; attribute float aSize; attribute float aGlyph; attribute float aKind; attribute float aHide;
uniform float uScale;
varying vec3 vColor; varying float vGlyph;
void main(){
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vec3 n = normalize(normalMatrix * aNormal);
  vec3 view = normalize(-mv.xyz);
  float ndv = abs(dot(n, view));
  float rim = pow(1.0 - ndv, 2.0);                       // 젤리 테두리가 조금 더 밝게
  vec3 L = normalize(vec3(-0.5, 0.8, 0.4));
  float spec = pow(max(dot(reflect(-L, n), view), 0.0), 18.0);   // 왼쪽 위 반짝이는 자국
  float b = 0.45 + 0.9 * rim;
  vec3 c = aColor * b + vec3(1.0) * spec * 0.9;
  if (aKind > 0.5 && aKind < 1.5) c = aColor * 1.3;       // 심
  if (aKind > 1.5 && aKind < 2.5) c = vec3(2.2);          // 눈
  if (aKind > 2.5) c = aColor * 0.16;                      // 아랫면은 어둡게 (위에서 볼 때 바닥 무늬가 비치지 않게)
  float dist = -mv.z;
  float haze = clamp(1.2 - dist / 34.0, 0.25, 1.0);
  vColor = c * haze * 0.34;
  vGlyph = aGlyph;
  gl_PointSize = aHide > 0.5 ? 0.0 : aSize * uScale / dist;
  gl_Position = projectionMatrix * mv;
}`;

const FRAG = /* glsl */`
uniform sampler2D uAtlas;
varying vec3 vColor; varying float vGlyph;
void main(){
  float col = mod(vGlyph, ${COLS}.0), row = floor(vGlyph / ${COLS}.0);
  vec2 uv = vec2((col + gl_PointCoord.x) / ${COLS}.0, 1.0 - (row + gl_PointCoord.y) / ${ROWS}.0);
  float a = texture2D(uAtlas, uv).r;
  if (a < 0.02) discard;
  gl_FragColor = vec4(vColor, a);
}`;

export function createView(container, swarm, opt = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: !!opt.capture });
  renderer.setPixelRatio(opt.pixelRatio ?? Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = labBackground();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 300);
  camera.position.set(3.4, 2.6, 7.0);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.target.set(0, 0.5, 0);
  controls.minDistance = 1.2; controls.maxDistance = 60;
  controls.maxPolarAngle = Math.PI * 0.49;                  // 바닥 아래로는 못 들어가게

  const uniforms = { uAtlas: { value: glyphAtlas() }, uScale: { value: 500 } };
  new THREE.TextureLoader().load(new URL('../img/glyph_atlas.png', import.meta.url).href, t => {
    t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
    uniforms.uAtlas.value = t;                               // 한글 글꼴이 없는 기기에서도 자모가 깨지지 않게
  }, undefined, () => {});
  const mat = new THREE.ShaderMaterial({ uniforms, vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });

  let points = null, geo = null;
  function attach() {
    if (points) { scene.remove(points); geo.dispose(); }
    geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(swarm.position, 3).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('aNormal', new THREE.BufferAttribute(swarm.normal, 3).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('aColor', new THREE.BufferAttribute(swarm.color, 3));
    geo.setAttribute('aSize', new THREE.BufferAttribute(swarm.size, 1));
    geo.setAttribute('aGlyph', new THREE.BufferAttribute(swarm.glyph, 1));
    geo.setAttribute('aKind', new THREE.BufferAttribute(swarm.kind, 1));
    geo.setAttribute('aHide', new THREE.BufferAttribute(swarm.hide, 1).setUsage(THREE.DynamicDrawUsage));
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e4);
    points = new THREE.Points(geo, mat);
    points.frustumCulled = false;
    scene.add(points);
  }
  attach();

  // 바닥: 점으로 된 격자
  const G = 60, gp = [];
  for (let i = -G; i <= G; i++) for (let j = -G; j <= G; j++) gp.push(i * 0.5, 0, j * 0.5);
  const floorGeo = new THREE.BufferGeometry();
  floorGeo.setAttribute('position', new THREE.Float32BufferAttribute(gp, 3));
  scene.add(new THREE.Points(floorGeo, new THREE.PointsMaterial({ color: 0x2f6f6a, size: 0.035, transparent: true, opacity: 0.7, depthWrite: false })));

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), swarm.p.glow, 0.4, 0.3);
  composer.addPass(bloom);

  let fitted = false;
  function resize() {
    const w = container.clientWidth, h = container.clientHeight;
    if (!fitted && !opt.capture && w / h < 0.8) {
      const k = Math.pow(0.8 / (w / h), 0.85);
      camera.position.sub(controls.target).multiplyScalar(k).add(controls.target);
    }
    fitted = true;
    renderer.setSize(w, h, false);
    renderer.domElement.style.width = w + 'px'; renderer.domElement.style.height = h + 'px';
    composer.setSize(w, h);
    camera.aspect = w / h; camera.updateProjectionMatrix();
    uniforms.uScale.value = renderer.getDrawingBufferSize(new THREE.Vector2()).y / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
  }
  resize();

  let follow = true;
  function render() {
    geo.attributes.position.needsUpdate = true;
    geo.attributes.aNormal.needsUpdate = true;
    geo.attributes.aHide.needsUpdate = true;
    bloom.strength = swarm.p.glow;
    if (follow) {
      const m = swarm.main.pos, tg = controls.target;
      const dx = (m[0] - tg.x) * 0.04, dz = (m[2] - tg.z) * 0.04, dy = (0.5 * swarm.main.R - tg.y) * 0.04;
      tg.x += dx; tg.y += dy; tg.z += dz; camera.position.x += dx; camera.position.y += dy; camera.position.z += dz;
    }
    controls.update();
    composer.render();
  }

  return {
    renderer, scene, geo, camera, controls, bloom, composer, resize, render, attach, uniforms,
    setFollow(v) { follow = v; },
    zoomTo(dist, height = 0.35) {
      const m = swarm.main.pos;
      controls.target.set(m[0], 0.5 * swarm.main.R, m[2]);
      const dir = camera.position.clone().sub(controls.target); dir.y = 0; dir.normalize();
      camera.position.copy(controls.target).addScaledVector(dir, dist); camera.position.y += dist * height;
    },
  };
}
