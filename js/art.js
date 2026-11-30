// The finish used on the tins in the intros: plain gold lacquer.
import * as THREE from 'three';

// One blank of plain gold lacquer, the way Gateway's tins come off the line.
// (x, y, w, h) in canvas pixels. Used as a colour map on a metallic material.
export function drawArt(g, x, y, w, h) {
  const grd = g.createLinearGradient(x, y, x, y + h);
  grd.addColorStop(0, '#dcbc74'); grd.addColorStop(0.5, '#d4b066'); grd.addColorStop(1, '#c9a35a');
  g.fillStyle = grd; g.fillRect(x, y, w, h);
  // faint lacquer grain
  for (let i = 0; i < w * h / 900; i++) {
    g.fillStyle = `rgba(90,60,10,${Math.random() * 0.05})`;
    g.fillRect(x + Math.random() * w, y + Math.random() * h, 30 + Math.random() * w * 0.25, 1);
  }
}

export function artTexture(px = 2048) {
  const c = document.createElement('canvas');
  c.width = px; c.height = Math.round(px * 6.4 / (2 * Math.PI * 3));
  drawArt(c.getContext('2d'), 0, 0, c.width, c.height);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
