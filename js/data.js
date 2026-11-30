// Gateway catalogue with what the 3D models need.
// dims in cm: round = [diameter, height], rect = [length, width, height]
// kind: slip (round, slip lid) · lever (round paint tin) · rect (slip lid) · plug (rect with round plug top)
// body / lid / trim: default lacquers, matched to Gateway's own product photos
export const USES = {
  spice: 'Spices & food',
  paint: 'Paints & adhesives',
  chemical: 'Dyes & chemicals',
  general: 'General purpose'
};

export const PRODUCTS = [
  { id: 'gmi-02', img: 2,  name: 'Round cookie tin, large',       kind: 'slip',  dims: [19, 7],          use: 'spice',    body: 'gold',      lid: 'gold',      trim: 'gold' },
  { id: 'gmi-04', img: 4,  name: 'Round cookie tin, medium',      kind: 'slip',  dims: [13, 6],          use: 'spice',    body: 'gold',      lid: 'gold',      trim: 'gold' },
  { id: 'gmi-15', img: 15, name: 'Curry powder box, 125 g',       kind: 'plug',  dims: [7.5, 5.5, 7],    use: 'spice',    body: 'gold',      lid: 'gold',      trim: 'gold',  fill: '125 g' },
  { id: 'gmi-18', img: 18, name: 'Curry powder box, 250 g',       kind: 'plug',  dims: [7.5, 5.5, 12.5], use: 'spice',    body: 'green',     lid: 'gold',      trim: 'gold',  fill: '250 g' },
  { id: 'gmi-19', img: 19, name: 'Curry powder box, 500 g',       kind: 'plug',  dims: [11, 8, 12.5],    use: 'spice',    body: 'green',     lid: 'gold',      trim: 'gold',  fill: '500 g' },
  { id: 'gmi-13', img: 13, name: 'Paint & adhesive tin, 50 ml',   kind: 'lever', dims: [5.5, 4],         use: 'paint',    body: 'green',     lid: 'green',     trim: 'gold',  fill: '50 ml' },
  { id: 'gmi-14', img: 14, name: 'Paint & adhesive tin, 100 ml',  kind: 'lever', dims: [5.5, 6],         use: 'paint',    body: 'green',     lid: 'green',     trim: 'tin',   fill: '100 ml' },
  { id: 'gmi-16', img: 16, name: 'Paint & adhesive tin, 200 ml',  kind: 'lever', dims: [7.5, 6],         use: 'paint',    body: 'green',     lid: 'green',     trim: 'gold',  fill: '200 ml' },
  { id: 'gmi-17', img: 17, name: 'Paint & adhesive tin, 500 ml',  kind: 'lever', dims: [8.5, 11],        use: 'paint',    body: 'tin',       lid: 'red',       trim: 'gold',  fill: '500 ml' },
  { id: 'gmi-08', img: 8,  name: 'Dyes & chemical box, 1 kg',     kind: 'plug',  dims: [16, 16, 12.5],   use: 'chemical', body: 'aubergine', lid: 'gold',      trim: 'gold',  fill: '1 kg' },
  { id: 'gmi-09', img: 9,  name: 'Dyes & chemical box, 1 kg tall',kind: 'plug',  dims: [15.5, 15.5, 19], use: 'chemical', body: 'vermilion', lid: 'black',     trim: 'tin',   fill: '1 kg' },
  { id: 'gmi-03', img: 3,  name: 'Square container',              kind: 'rect',  dims: [6.5, 6.5, 6.5],  use: 'general',  body: 'vermilion', lid: 'vermilion', trim: 'tin' },
  { id: 'gmi-05', img: 5,  name: 'Flat rectangular tin, small',   kind: 'rect',  dims: [14.5, 9, 4],     use: 'general',  body: 'red',       lid: 'red',       trim: 'tin' },
  { id: 'gmi-06', img: 6,  name: 'Flat rectangular tin, medium',  kind: 'rect',  dims: [17, 13, 5.5],    use: 'general',  body: 'cobalt',    lid: 'white',     trim: 'tin' },
  { id: 'gmi-10', img: 10, name: 'Rectangular tin, large',        kind: 'rect',  dims: [25, 15, 6.5],    use: 'general',  body: 'gold',      lid: 'gold',      trim: 'gold' },
  { id: 'gmi-11', img: 11, name: 'Rectangular tin, deep',         kind: 'rect',  dims: [26, 15, 8],      use: 'general',  body: 'lime',      lid: 'green',     trim: 'tin' },
  { id: 'gmi-12', img: 12, name: 'Rectangular tray tin, XL',      kind: 'rect',  dims: [33, 22.5, 5],    use: 'general',  body: 'red',       lid: 'gold',      trim: 'gold' },
  { id: 'gmi-01', img: 1,  name: 'Mini round box',                kind: 'slip',  dims: [5, 1.5],         use: 'general',  body: 'yellow',    lid: 'red',       trim: 'tin' },
  { id: 'gmi-07', img: 7,  name: 'Mini rectangular box',          kind: 'rect',  dims: [6, 4.5, 1.5],    use: 'general',  body: 'gold',      lid: 'gold',      trim: 'gold' }
];

export const byId = id => PRODUCTS.find(p => p.id === id);

export function fmtDims(p) {
  return p.dims.length === 2 ? `Ø ${p.dims[0]} × ${p.dims[1]} cm` : `${p.dims.join(' × ')} cm`;
}
export function footprint(p) {
  return p.dims.length === 2 ? `Ø ${p.dims[0]} cm` : `${p.dims[0]} × ${p.dims[1]} cm`;
}
