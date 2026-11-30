// Intro B — exploded view: a plain gold tin floats apart into its four parts,
// labelled like a technical drawing, and assembles as you scroll.
import * as THREE from 'three';
import { studio, lacquer, bottomProfile, shadowMesh } from './tinlib.js';
import { artTexture } from './art.js';

const section = document.querySelector('[data-xray]');
if (section) init();

function init() {
  const stage = section.querySelector('.xray-stage');
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); }
  catch (e) { section.classList.add('no-gl'); return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  stage.prepend(renderer.domElement);
  renderer.domElement.setAttribute('aria-hidden', 'true');

  const scene = new THREE.Scene();
  scene.environment = studio(renderer);
  const key = new THREE.DirectionalLight(0xffffff, 1.2); key.position.set(-5, 10, 7); scene.add(key);
  const camera = new THREE.PerspectiveCamera(26, 1, 0.1, 200);

  const R = 3, H = 6.4, rp = R * 0.74;
  const V = (r, y) => new THREE.Vector2(r, y);
  const rig = new THREE.Group(); scene.add(rig);
  const gold = lacquer('gold');

  // parts, each built in place at its assembled position
  const base = new THREE.Mesh(new THREE.LatheGeometry(bottomProfile(R), 160), gold);
  const bodyH = H - 0.27 - 0.25;
  const bodyGeo = new THREE.CylinderGeometry(R, R, bodyH, 160, 1, true);
  bodyGeo.translate(0, 0.25 + bodyH / 2, 0);
  const body = new THREE.Group();
  body.add(new THREE.Mesh(bodyGeo, new THREE.MeshPhysicalMaterial({ map: artTexture(), metalness: 1, roughness: 0.24, clearcoat: 0.5, clearcoatRoughness: 0.15, side: THREE.DoubleSide })));
  body.children[0].rotation.y = -Math.PI / 2; // keep the seam away from the viewer
  const lid = new THREE.Mesh(new THREE.LatheGeometry([V(R, H - 0.27), V(R + 0.03, H - 0.22), V(R + 0.05, H - 0.12), V(R + 0.045, H - 0.035), V(R - 0.01, H), V(R - 0.07, H - 0.02),
    V(R - 0.1, H - 0.07), V(rp + 0.1, H - 0.07), V(rp + 0.07, H - 0.3), V(rp + 0.02, H - 0.32)], 160), gold);
  const cap = new THREE.Group();
  cap.add(new THREE.Mesh(new THREE.LatheGeometry([V(rp + 0.02, H - 0.32), V(rp, H - 0.12), V(rp - 0.03, H - 0.035), V(rp - 0.08, H - 0.03), V(rp - 0.12, H - 0.09), V(rp - 0.14, H - 0.17), V(0, H - 0.17)], 160), gold));
  [base, body, lid, cap].forEach(o => rig.add(o));
  const shadow = shadowMesh(); shadow.scale.setScalar(R * 4.2); rig.add(shadow);

  // exploded offsets (y) and the anchor on each part for its callout
  const PARTS = [
    { obj: cap,  off: 8.2, tilt: 0.22, anchor: [rp * 0.95, H - 0.17, 0] },
    { obj: lid,  off: 4.9,  tilt: -0.12, anchor: [R + 0.05, H - 0.12, 0] },
    { obj: body, off: 0,    tilt: 0,    anchor: [R, H * 0.5, 0] },
    { obj: base, off: -3.4, tilt: 0.1,  anchor: [R + 0.05, 0.12, 0] }
  ];
  const svg = section.querySelector('.callouts');
  const rows = [...svg.querySelectorAll('g[data-part]')];

  const clamp01 = v => Math.min(Math.max(v, 0), 1);
  const ease = t => t * t * (3 - 2 * t);
  const seg = (p, a, b) => ease(clamp01((p - a) / (b - a)));
  const v3 = new THREE.Vector3();
  let W = 1, Hh = 1, narrow = false, mx = 0, my = 0, sx = 0, sy = 0;

  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - 0.5; my = e.clientY / innerHeight - 0.5; }, { passive: true });

  const copy = section.querySelector('.intro-copy'), endCopy = section.querySelector('.xray-end'), hint = section.querySelector('.scroll-hint');

  function apply(pp, t) {
    // assembly order: base, lid, cap (the body stays put)
    const k = [seg(pp, 0.52, 0.66), seg(pp, 0.36, 0.5), 0, seg(pp, 0.18, 0.32)]; // cap, lid, body, base
    PARTS.forEach((P, i) => {
      const e = 1 - k[i];
      const bob = Math.sin(t * 0.9 + i * 1.7) * 0.18 * e;
      P.obj.position.y = P.off * e + bob;
      P.obj.rotation.z = P.tilt * e;
      P.obj.rotation.x = P.tilt * 0.6 * e;
    });
    shadow.material.opacity = 0.3 + 0.7 * seg(pp, 0.18, 0.32);
    // the whole tin turns slowly, faster once it is together; the cursor tips it a little
    sx += (mx - sx) * 0.05; sy += (my - sy) * 0.05;
    rig.rotation.y = -0.5 + t * 0.12 + seg(pp, 0.66, 1) * Math.PI * 0.9 + sx * 0.5;
    rig.rotation.x = sy * 0.12;
    const spread = 1 - seg(pp, 0.2, 0.66);
    // pull back while the parts are apart so the whole stack fits, then close in on the finished tin
    camera.position.set(narrow ? 2 : 6, 5 + spread * 2.5, (narrow ? 50 : 33) + spread * (narrow ? 34 : 17));
    camera.lookAt(narrow ? 0 : -3.4, 3.2 + spread * 2.6 - (narrow ? 1.6 + spread * 2.4 : 0), 0); // phones: lift the stack clear of the headline

    // callouts follow the parts
    rows.forEach((g, i) => {
      const P = PARTS[i];
      v3.set(...P.anchor); P.obj.localToWorld(v3); v3.project(camera);
      const ax = (v3.x * 0.5 + 0.5) * W, ay = (-v3.y * 0.5 + 0.5) * Hh;
      const lx = narrow ? W - 20 : Math.min(W - 260, ax + 140);
      const tx = narrow ? W - 20 : lx + 14;
      g.querySelector('line').setAttribute('x1', ax); g.querySelector('line').setAttribute('y1', ay);
      g.querySelector('line').setAttribute('x2', lx); g.querySelector('line').setAttribute('y2', ay);
      g.querySelector('circle').setAttribute('cx', ax); g.querySelector('circle').setAttribute('cy', ay);
      g.querySelectorAll('text').forEach((tEl, j) => { tEl.setAttribute('x', tx); tEl.setAttribute('y', ay + (j ? 16 : -4)); tEl.setAttribute('text-anchor', narrow ? 'end' : 'start'); });
      const fade = i === 2 ? 1 - seg(pp, 0.6, 0.7) : 1 - k[i];
      g.style.opacity = fade * (1 - seg(pp, 0.62, 0.7));
    });

    copy.style.opacity = 1 - seg(pp, 0.08, 0.16);
    copy.style.transform = `translateY(${-seg(pp, 0.08, 0.16) * 24}px)`;
    if (hint) hint.style.opacity = 1 - seg(pp, 0, 0.05);
    endCopy.style.opacity = seg(pp, 0.74, 0.84);
    endCopy.style.transform = `translateY(${(1 - seg(pp, 0.74, 0.84)) * 24}px)`;
    endCopy.style.pointerEvents = pp > 0.8 ? 'auto' : 'none';
  }

  const tag = section.querySelector('.xray-tag');
  function resize() {
    const r = stage.getBoundingClientRect(); W = r.width; Hh = r.height;
    narrow = W / Hh < 0.9;
    renderer.setSize(W, Hh, false);
    camera.aspect = W / Hh; camera.zoom = 1; camera.clearViewOffset();
    if (narrow) fitPhone(r);
    svg.setAttribute('viewBox', `0 0 ${W} ${Hh}`);
  }
  // Phones: scale and shift the picture so the exploded stack sits in the gap
  // between the FIG. 1 label and the headline, whatever the screen's height.
  function fitPhone(r) {
    camera.position.set(2, 7.5, 84);
    camera.lookAt(0, 1.8, 0);
    camera.updateProjectionMatrix(); camera.updateMatrixWorld();
    const py = y => (-v3.set(0, y, 0).project(camera).y * 0.5 + 0.5) * Hh;
    const y0 = py(H + 8.2 + 0.9), y1 = py(-3.4 - 0.9); // top of the cap, bottom of the base, with room for tilt and bob
    const top = tag.getBoundingClientRect().bottom - r.top + 14;
    const bottom = copy.getBoundingClientRect().top - r.top - 14;
    if (bottom - top < 120) return;
    const z = Math.min(1, (bottom - top) / (y1 - y0));
    const mid = Hh / 2 + ((y0 + y1) / 2 - Hh / 2) * z;
    camera.zoom = z;
    camera.setViewOffset(W, Hh, 0, mid - (top + bottom) / 2, W, Hh);
  }
  new ResizeObserver(resize).observe(stage); resize();
  document.fonts?.ready.then(resize);

  let target = 0, p = 0;
  const readScroll = () => {
    // guard: before layout settles the span can be 0, and 0/0 would poison every frame with NaN
    const r = section.getBoundingClientRect(), span = r.height - innerHeight;
    target = span > 0 ? clamp01(-r.top / span) : 0;
  };
  const forced = new URLSearchParams(location.search).get('p');
  if (forced !== null) target = +forced; else { addEventListener('scroll', readScroll, { passive: true }); addEventListener('resize', readScroll); readScroll(); }
  p = target;

  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let visible = true, last = performance.now(), clock = 0;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible) requestAnimationFrame(loop); }).observe(section);
  function loop(now) {
    const dt = Math.min((now - last) / 1000, 0.05); last = now;
    if (!reduce) clock += dt;
    if (!Number.isFinite(p)) p = target;
    p += (target - p) * Math.min(dt * 7, 1);
    apply(p, clock); renderer.render(scene, camera);
    if (visible) requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
}
