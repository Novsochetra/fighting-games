import { add, blendVectors, scale } from '../../lib/vectors.js';
import { PART, SKIN } from '../materials.js';
import { hull, mirrored, round } from '../shapes.js';

// [share of the way back, share of the half thickness]: a sharp front, a crest, a blunt back.
const BLADE = [
  [0, 0],
  [0.3, 1],
  [1, 0.4],
];

const sided = (part, side) => part + (side > 0 ? 1 : 0);

// slices: [place, half width, top, bottom, skin of the band behind it]
export function addBody(mesh, slices, part = PART.hull) {
  const rings = slices.map(([place, wide, top, low]) => hull(place, wide, top, low));
  const skins = slices.slice(0, -1).map(([, , , , skin = SKIN.camo]) => skin);

  mesh.loft(rings, skins, part);
}

export function capBody(mesh, [place, wide, top, low], skin) {
  mesh.face(hull(place, wide, top, low), [0, 0, 0], { skin, part: PART.hull });
}

export const addCanopy = (mesh, slices) =>
  addBody(
    mesh,
    slices.map((slice) => [...slice, SKIN.canopy]),
    PART.canopy,
  );

export function addWing(mesh, side, { outline, thickness, skin = SKIN.camo, part = PART.wing }) {
  const place = part === PART.hull ? part : sided(part, side);
  mesh.plate({ outline: mirrored(outline, side), thickness, lift: [0, 1, 0], skin, part: place });
}

// A fin leans `lean` metres outward for each metre up; its corners are [up, place] on that slope.
export function addFin(mesh, side, { foot, lean, corners, thickness, skin = SKIN.camo }) {
  const outline = corners.map(([rise, place]) => [
    side * (foot[0] + rise * lean),
    foot[1] + rise,
    place,
  ]);
  const length = Math.hypot(1, lean);
  const lift = [side / length, -lean / length, 0];

  mesh.plate({ outline, thickness, lift, skin, part: sided(PART.fin, side) });
}

// A wing or fin with a real section. Stations run from root to tip, [front, back, thickness, skins
// from there on]; the skins go from front to back, one for each step of the profile.
export function addBlade(mesh, side, { stations, lift = [0, 1, 0], profile = BLADE, part }) {
  const rings = stations.map(([front, back, thick]) => {
    const half = (sign) =>
      profile.map(([along, rise]) =>
        add(blendVectors(front, back, along), scale(lift, (sign * rise * thick) / 2)),
      );

    return mirrored([...half(1), ...half(-1).slice(1).reverse()], side);
  });

  const last = profile.length - 1;
  rings.slice(1).forEach((far, i) => {
    const near = rings[i];
    const skins = stations[i][3];
    const center = scale([...near, ...far].reduce(add), 0.5 / near.length);
    near.forEach((corner, j) => {
      const next = (j + 1) % near.length;
      const skin = skins[Math.min(j, last * 2 - j, skins.length - 1)];
      mesh.face([corner, near[next], far[next], far[j]], center, { skin, part });
    });
  });

  const tip = rings[rings.length - 1];
  const tipSkins = stations[stations.length - 2][3];
  mesh.face(tip, rings[0][0], { skin: tipSkins[tipSkins.length - 1], part });
}

// A box with cut corners along the hull; `rake` metres its upper edge leans ahead of the lower one.
function boxAt([place, inner, outer, top, low], rake) {
  const cut = Math.min(outer - inner, top - low) * 0.26;
  const corners = [
    [inner, top - cut],
    [inner + cut, top],
    [outer - cut, top],
    [outer, top - cut],
    [outer, low + cut],
    [outer - cut, low],
    [inner + cut, low],
    [inner, low + cut],
  ];

  return corners.map(([x, y]) => [x, y, place + (rake * (y - low)) / (top - low)]);
}

// Slices from the open mouth back: [place, inner, outer, top, low, skin of the band behind it].
export function addDuct(mesh, side, slices, rake = 0) {
  const rings = slices.map((slice, i) => mirrored(boxAt(slice, i === 0 ? rake : 0), side));
  const skins = slices.slice(0, -1).map(([, , , , , skin = SKIN.camo]) => skin);
  const look = { skin: SKIN.dark, part: PART.hull };
  mesh.loft(rings, skins, look.part);
  mesh.face(rings[0], rings[1][0], { ...look, skin: skins[0] });

  const middle = scale(rings[0].reduce(add), 1 / rings[0].length);
  const mouth = rings[0].map((corner) => add(blendVectors(corner, middle, 0.2), [0, 0, 0.05]));
  mesh.face(mouth, rings[1][0], look);
}

export function addNozzle(
  mesh,
  { x = 0, y = 0, place, radius, long = 2.6, sides = 10, lip = SKIN.metal },
) {
  const part = sided(PART.nozzle, x || 1);
  const ringAt = (back, wide) => round({ x, y, z: place - back, radius: wide, sides });
  const rings = [ringAt(0, radius), ringAt(long * 0.58, radius), ringAt(long, radius * 0.8)];

  mesh.loft(rings, [SKIN.metal, lip], part);
  mesh.face(ringAt(long * 0.94, radius * 0.74), [x, y, 0], { skin: SKIN.glow, part });
}

export function addRails(mesh, rails) {
  for (const [x, y, place] of rails) {
    const outline = [
      [x, y + 0.26, place + 1],
      [x, y + 0.26, place - 1.1],
      [x, y + 0.44, place - 1.2],
      [x, y + 0.44, place + 0.9],
    ];
    const thickness = [0.12, 0.12, 0.12, 0.12];
    mesh.plate({ outline, thickness, lift: [1, 0, 0], skin: SKIN.dark, part: PART.hull });
  }
}
