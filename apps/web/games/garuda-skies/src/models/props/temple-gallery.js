import { STUFF } from '../materials.js';
import { addHall, addStairs } from './temple-blocks.js';
import { extrude, frameAt, redented, sidesOf } from './temple-kit.js';

const { stone, stoneDark, gold, rockDark } = STUFF;

const NAVE = { half: 5, wall: 11, roof: 6.4 };
const PILLAR = { away: 9.6, wide: 0.95, foot: 1.4, head: 6.8 };

function addPillar(mesh, side, { place, low, size }) {
  const { away, wide, foot, head } = PILLAR;
  const at = (along, out, y) => side.spot(place + along * size, out * size, low + y * size);
  const core = at(0, away - 2, 3);
  const front = [
    at(-wide, away, foot),
    at(wide, away, foot),
    at(wide, away, head),
    at(-wide, away, head),
  ];
  mesh.face(front, core, { skin: stone, part: 0.06 });

  for (const edge of [-wide, wide]) {
    const cheek = [at(edge, away, foot), at(edge, away - 2, foot), at(edge, away - 2, head)];
    mesh.face([...cheek, at(edge, away, head)], core, { skin: stone, part: 0 });
  }
}

function addAisle(mesh, side, { half, low, size, bay }) {
  const line = [
    [10.8, 0, stone],
    [10.8, 1.4, gold],
    [7.6, 1.4, rockDark],
    [7.6, 6.8, gold],
    [10.6, 6.8, gold],
    [10.6, 7.8, stoneDark],
    [8.4, 9.4, stoneDark],
    [5, 10.2, stone],
  ].map(([away, y, skin]) => [away * size, low + y * size, skin]);
  extrude(mesh, side, { from: -half, upto: half, core: [5 * size, low + 3 * size], line });

  const count = Math.floor((half * 2) / bay);
  for (let i = 0; i < count; i++) {
    addPillar(mesh, side, { place: (i + 0.5 - count / 2) * bay, low, size });
  }
}

function addWindows(mesh, side, { half, low, size, bay }) {
  const count = Math.floor((half * 2) / bay);
  const away = -NAVE.half * size - 0.2;

  for (let i = 0; i < count; i++) {
    const middle = (i + 0.5 - count / 2) * bay;
    const pane = [
      [-0.27, 2.6],
      [0.27, 2.6],
      [0.27, 7.6],
      [-0.27, 7.6],
    ].map(([along, y]) => side.spot(middle + along * bay, away, low + y * size));
    mesh.face(pane, side.spot(middle, 0, low), { skin: rockDark, part: 0 });
  }
}

function addFinials(mesh, side, { half, low, size, bay }) {
  const top = low + (NAVE.wall + NAVE.roof) * size;
  const count = Math.floor(half / bay);

  for (let i = -count; i <= count; i++) {
    const spike = [
      side.spot(i * bay - size * 1.3, 0, top - 0.4),
      side.spot(i * bay + size * 1.3, 0, top - 0.4),
      side.spot(i * bay, 0, top + size * 2.8),
    ];
    mesh.face(spike, side.spot(0, -40, top), { skin: gold, part: 0.08 });
  }
}

export function addPavilion(mesh, { x, deep, low, size, long, tiers = 3 }) {
  for (const east of [false, true]) {
    const frame = frameAt({ x, deep, east });
    const nave = { half: NAVE.half * size, low, wall: NAVE.wall * size * 1.06, roof: 7 * size };
    addHall(mesh, frame, { ...nave, from: -long, upto: long });
    const outer = { half: nave.half * 0.8, low, wall: nave.wall * 0.74, roof: nave.roof * 0.8 };
    addHall(mesh, frame, { ...outer, from: -long * 1.42, upto: long * 1.42 });
  }

  let y = low + (NAVE.wall + 5) * size;
  for (let i = 0; i < tiers; i++) {
    const radius = NAVE.half * size * (1.16 - i * 0.24);
    const tall = size * (4.4 - i * 0.5);
    const rings = [
      redented(y, radius * 0.9),
      redented(y + tall * 0.62, radius * 0.9),
      redented(y + tall * 0.74, radius * 1.08),
      redented(y + tall, radius * 0.72),
    ].map((ring) => ring.map(([left, high, far]) => [left + x, high, far + deep]));
    mesh.loft(rings, [stoneDark, gold, stone], 0.02);
    y += tall;
  }
}

export function addWing(mesh, side, { half, low, size, bay }) {
  const nave = { half: NAVE.half * size, low, wall: NAVE.wall * size, roof: NAVE.roof * size };
  addHall(mesh, side, { ...nave, from: -half, upto: half, gables: false });
  addAisle(mesh, side, { half, low, size, bay });
  addWindows(mesh, side, { half, low, size, bay });
  addFinials(mesh, side, { half, low, size, bay: bay * 2 });
}

export function addGalleries(mesh, { halfX, halfZ, low, size, bay, gates = [0], corners = true }) {
  for (const side of sidesOf(halfX, halfZ)) {
    addWing(mesh, side, { half: side.half, low, size, bay });

    for (const place of side.out[0] < 0 ? gates : [0]) {
      const [x, , deep] = side.spot(place, 0, 0);
      addPavilion(mesh, { x, deep, low, size: size * 1.12, long: 15 * size });
    }
  }

  for (const [signX, signZ] of corners ? CORNERS : []) {
    const spot = { x: signX * halfX, deep: signZ * halfZ };
    addPavilion(mesh, { ...spot, low, size: size * 1.06, long: 13 * size, tiers: 2 });
  }
}

export const CORNERS = [
  [1, 1],
  [-1, 1],
  [-1, -1],
  [1, -1],
];

export function addAllStairs(mesh, { halfX, halfZ, places = [0], ...steps }) {
  for (const side of sidesOf(halfX, halfZ)) {
    places.forEach((place) => addStairs(mesh, side, { place, ...steps }));
  }
}
