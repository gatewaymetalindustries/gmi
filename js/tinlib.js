// Shared 3D pieces: studio lighting, tinplate and lacquer materials,
// and geometry for Gateway's four tin types, built at real dimensions (cm).
import * as THREE from 'three';

export const FINISHES = {
  tin:       { name: 'Plain tinplate', hex: '#cfd5da', color: 0xe2e6e9, metalness: 1,    roughness: 0.13,  clearcoat: 0,   brushed: true },
  gold:      { name: 'Gold',           hex: '#cfa95a', color: 0xd6b064, metalness: 1,    roughness: 0.24, clearcoat: 0.5, brushed: true },
  red:       { name: 'GMI red',        hex: '#a3121b', color: 0x9e1019, metalness: 0.45, roughness: 0.3,  clearcoat: 1 },
  vermilion: { name: 'Vermilion',      hex: '#d4521c', color: 0xd04a17, metalness: 0.45, roughness: 0.3,  clearcoat: 1 },
  yellow:    { name: 'Yellow',         hex: '#e3b21c', color: 0xe0ac16, metalness: 0.45, roughness: 0.3,  clearcoat: 1 },
  lime:      { name: 'Lime',           hex: '#a8c23a', color: 0x9fbb2f, metalness: 0.4,  roughness: 0.32, clearcoat: 1 },
  green:     { name: 'Bottle green',   hex: '#1e5a35', color: 0x1b5230, metalness: 0.5,  roughness: 0.3,  clearcoat: 1 },
  cobalt:    { name: 'Cobalt',         hex: '#1f57b8', color: 0x1c52b0, metalness: 0.45, roughness: 0.3,  clearcoat: 1 },
  aubergine: { name: 'Aubergine',      hex: '#3a2756', color: 0x33224d, metalness: 0.5,  roughness: 0.3,  clearcoat: 1 },
  black:     { name: 'Black',          hex: '#1b1b1c', color: 0x161617, metalness: 0.4,  roughness: 0.32, clearcoat: 1 },
  white:     { name: 'White',          hex: '#eeeeea', color: 0xeeeee9, metalness: 0.05, roughness: 0.36, clearcoat: 1 }
};

// Bright product-photo studio for the metal to reflect
export function studio(renderer, warm = false) {
  const pmrem = new THREE.PMREMGenerator(renderer);
  const s = new THREE.Scene();
  s.add(new THREE.Mesh(new THREE.SphereGeometry(30, 32, 16), new THREE.MeshBasicMaterial({ color: warm ? 0x57534d : 0x8a9096, side: THREE.BackSide })));
  // warm = the dark film studio; otherwise the pale configurator studio
  const floor = new THREE.Mesh(new THREE.CircleGeometry(30, 32), new THREE.MeshBasicMaterial({ color: warm ? 0x161617 : 0x9a9ea2 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -6; s.add(floor);
  const box = (w, h, x, y, z, k, tint = 0xffffff) => {
    const c = new THREE.Color(tint).multiplyScalar(k);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m);
  };
  box(18, 7, 0, 14, 2, warm ? 5 : 4.2);      // overhead softbox
  box(5, 15, -13, 3, 5, 3.4, warm ? 0xfff1df : 0xffffff); // key, left
  box(4, 12, 13, 2, -3, 2.2);                // rim, right
  box(warm ? 30 : 14, warm ? 7 : 3, 0, warm ? 7 : 1, 16, warm ? 1.5 : 1.3); // front fill: the band flat sheets reflect
  box(3, 22, -8, 2, 14, warm ? 4.5 : 3.6);   // tall strip lights either side of camera: the chrome highlights
  box(2.4, 22, 9, 2, 12, warm ? 3 : 2.6);
  box(2, 15, 7, 2, 12, 0.05);                // black flag: dark edge line on cylinders
  box(2, 15, -9, 2, -10, 0.05);
  const tex = pmrem.fromScene(s, 0.02).texture;
  pmrem.dispose();
  return tex;
}

// Fine brushed grain for raw tinplate
let grain;
export function brushedTexture() {
  if (grain) return grain;
  const c = document.createElement('canvas'); c.width = 1024; c.height = 256;
  const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.fillRect(0, 0, 1024, 256);
  for (let i = 0; i < 1800; i++) {
    const y = Math.random() * 256, a = Math.random() * 0.028;
    g.fillStyle = `rgba(0,0,0,${a})`;
    g.fillRect(Math.random() * 1024, y, 60 + Math.random() * 500, 0.6 + Math.random() * 0.8);
  }
  grain = new THREE.CanvasTexture(c);
  grain.wrapS = grain.wrapT = THREE.RepeatWrapping;
  grain.colorSpace = THREE.SRGBColorSpace;
  return grain;
}

export function lacquer(key) {
  const m = new THREE.MeshPhysicalMaterial({ side: THREE.DoubleSide });
  setFinish(m, key);
  return m;
}
export function setFinish(m, key) {
  const f = FINISHES[key] || FINISHES.tin;
  m.color.setHex(f.color);
  m.metalness = f.metalness; m.roughness = f.roughness;
  m.clearcoat = f.clearcoat; m.clearcoatRoughness = 0.12;
  m.map = f.brushed ? brushedTexture() : null;
  m.anisotropy = 0; // tinplate is near-mirror; a brushed smear makes it read as dull grey
  m.needsUpdate = true;
}

// ── Profiles ──
const V = (r, y) => new THREE.Vector2(Math.max(r, 0), y);
const SEG = 160;

export function bottomProfile(R) {
  return [V(0, 0.07), V(R - 0.2, 0.07), V(R - 0.12, 0.025), V(R - 0.03, 0), V(R + 0.035, 0.04), V(R + 0.05, 0.13), V(R + 0.03, 0.21), V(R, 0.25)];
}
export function slipLidProfile(R, H, s) {
  const ring = Math.min(0.45, R * 0.12);
  return [V(R + 0.07, H - s), V(R + 0.11, H - s + 0.04), V(R + 0.11, H - s + 0.12), V(R + 0.075, H - s + 0.16),
          V(R + 0.075, H - 0.1), V(R + 0.05, H - 0.03), V(R - 0.02, H), V(R - ring * 0.5, H - 0.005),
          V(R - ring * 0.75, H - 0.06), V(R - ring * 1.1, H - 0.06), V(R - ring * 1.35, H - 0.018), V(0, H - 0.018)];
}
function roundedRect(w, d, r) {
  const s = new THREE.Shape(), x = -w / 2, y = -d / 2;
  r = Math.min(r, w / 2, d / 2);
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + d - r); s.quadraticCurveTo(x + w, y + d, x + w - r, y + d);
  s.lineTo(x + r, y + d); s.quadraticCurveTo(x, y + d, x, y + d - r);
  s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return s;
}
function slab(w, d, r, h, bevel = 0) {
  const g = new THREE.ExtrudeGeometry(roundedRect(w - bevel * 2, d - bevel * 2, Math.max(r - bevel, 0.05)), {
    depth: h - bevel * 2, curveSegments: 10, bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 4
  });
  g.rotateX(-Math.PI / 2);
  g.translate(0, bevel, 0);
  return g;
}

/**
 * Build a tin. Returns { group, lid, parts, info }
 * mats: { body, lid, trim } materials. Group origin is the centre of the base.
 */
export function buildTin(p, mats) {
  const group = new THREE.Group(), lid = new THREE.Group();
  group.add(lid);
  const add = (geo, mat, parent = group) => { const m = new THREE.Mesh(geo, mat); parent.add(m); return m; };
  const info = { kind: p.kind };

  if (p.kind === 'slip' || p.kind === 'lever') {
    const [D, H] = p.dims, R = D / 2;
    add(new THREE.LatheGeometry(bottomProfile(R), SEG), mats.trim);
    if (p.kind === 'slip') {
      const s = THREE.MathUtils.clamp(H * 0.27, 0.45, 1.8);
      add(new THREE.LatheGeometry([V(R, 0.25), V(R, H - s + 0.04), V(R - 0.06, H - s + 0.12), V(R - 0.06, H - 0.12)], SEG), mats.body);
      add(new THREE.LatheGeometry(slipLidProfile(R, H, s), SEG), mats.lid, lid);
      const ring = Math.min(0.45, R * 0.12);
      Object.assign(info, { outer: R + 0.11, H, lidY: H - s, logo: { y: H - 0.012, r: R - ring * 1.5, round: true }, hingeX: R + 0.11 });
    } else {
      const rp = R * 0.76;
      add(new THREE.LatheGeometry([V(R, 0.25), V(R, H - 0.27)], SEG), mats.body);
      add(new THREE.LatheGeometry([V(R, H - 0.27), V(R + 0.03, H - 0.22), V(R + 0.05, H - 0.12), V(R + 0.045, H - 0.035), V(R - 0.01, H), V(R - 0.07, H - 0.02),
        V(R - 0.1, H - 0.07), V(rp + 0.1, H - 0.07), V(rp + 0.07, H - 0.3), V(rp + 0.02, H - 0.32)], SEG), mats.trim);
      add(new THREE.LatheGeometry([V(rp + 0.02, H - 0.32), V(rp, H - 0.12), V(rp - 0.03, H - 0.035), V(rp - 0.08, H - 0.03), V(rp - 0.12, H - 0.09), V(rp - 0.14, H - 0.17), V(0, H - 0.17)], SEG), mats.lid, lid);
      Object.assign(info, { outer: R + 0.05, H, lidY: H - 0.3, logo: { y: H - 0.165, r: rp - 0.17, round: true }, hingeX: rp });
    }
    // welded side seam
    const seamTop = p.kind === 'slip' ? info.lidY : H - 0.27;
    const seam = add(new THREE.BoxGeometry(0.05, seamTop - 0.25, 0.02), mats.trim);
    seam.position.set(0, 0.25 + (seamTop - 0.25) / 2, R + 0.006);
    info.footprint = { round: true, R: info.outer };
  } else {
    const [W, Dp, H] = p.dims, r = Math.min(W, Dp) * 0.09 + 0.25;
    // rolled bead at the base
    add(slab(W + 0.08, Dp + 0.08, r + 0.04, 0.22, 0.06), mats.trim);
    if (p.kind === 'rect') {
      const s = THREE.MathUtils.clamp(H * 0.3, 0.5, 2.2);
      // body runs from the base bead to just inside the lid
      const body = add(slab(W, Dp, r, H - s - 0.1, 0), mats.body); body.position.y = 0.2;
      const L = add(slab(W + 0.16, Dp + 0.16, r + 0.08, s, 0.12), mats.lid, lid); L.position.y = H - s;
      add(slab(W + 0.2, Dp + 0.2, r + 0.1, 0.12, 0.04), mats.trim, lid).position.y = H - s; // lid bead
      Object.assign(info, { H, lidY: H - s, logo: { y: H + 0.004, w: W * 0.62, d: Dp * 0.62 }, hingeX: W / 2 + 0.1 });
    } else {
      // plug-top box: full-height body, round opening with a plug lid
      const body = add(slab(W, Dp, r, H - 0.32, 0.1), mats.body); body.position.y = 0.2;
      add(slab(W + 0.06, Dp + 0.06, r + 0.03, 0.14, 0.05), mats.trim).position.y = H - 0.14; // top seam bead
      const rp = Math.min(W, Dp) * 0.27;
      const ring = add(new THREE.TorusGeometry(rp + 0.12, 0.11, 16, 96), mats.trim);
      ring.rotation.x = Math.PI / 2; ring.position.y = H + 0.02;
      const plug = add(new THREE.CylinderGeometry(rp, rp, 0.22, 96), mats.lid, lid); plug.position.y = H + 0.03;
      add(new THREE.TorusGeometry(rp - 0.08, 0.06, 12, 96), mats.lid, lid).rotation.x = Math.PI / 2;
      lid.children[lid.children.length - 1].position.y = H + 0.15;
      Object.assign(info, { H, lidY: H, logo: { y: H + 0.145, r: rp - 0.2, round: true }, hingeX: rp + 0.12 });
    }
    info.footprint = { round: false, W: W + 0.2, D: Dp + 0.2 };
  }
  return { group, lid, info };
}

// Contact shadow under a tin
export function shadowMesh() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(128, 128, 8, 128, 128, 128);
  grd.addColorStop(0, 'rgba(0,0,0,0.6)'); grd.addColorStop(0.5, 'rgba(0,0,0,0.22)'); grd.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = grd; g.fillRect(0, 0, 256, 256);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.position.y = 0.003;
  return m;
}

export function disposeGroup(g) {
  g.traverse(o => { if (o.geometry) o.geometry.dispose(); });
}
