import { STUFF } from '../materials.js';
import { square } from '../shapes.js';
import { extrude, moved } from './temple-kit.js';

const { stone, stoneDark, gold, rockDark } = STUFF;

const roofLine = (half, low, tall) => [
  [half * 1.14, low, gold],
  [half * 1.14, low + tall * 0.1, stone],
  [half * 0.86, low + tall * 0.52, stone],
  [half * 0.46, low + tall * 0.84, stoneDark],
  [0, low + tall, stoneDark],
  [-half * 0.46, low + tall * 0.84, stone],
  [-half * 0.86, low + tall * 0.52, stone],
  [-half * 1.14, low + tall * 0.1, gold],
  [-half * 1.14, low, gold],
];

function addGable(mesh, frame, { place, half, low, wall, roof }) {
  const top = low + wall;
  const inside = frame.spot(0, 0, top);
  const flame = [
    [half * 1.26, top - 0.4],
    [half * 1.2, top + roof * 0.42],
    [half * 0.62, top + roof * 0.98],
    [0, top + roof * 1.42],
    [-half * 0.62, top + roof * 0.98],
    [-half * 1.2, top + roof * 0.42],
    [-half * 1.26, top - 0.4],
  ].map(([away, y]) => frame.spot(place, away, y));
  const door = [
    [half * 0.46, low],
    [half * 0.46, top - wall * 0.12],
    [-half * 0.46, top - wall * 0.12],
    [-half * 0.46, low],
  ].map(([away, y]) => frame.spot(place * 1.004 + Math.sign(place) * 0.3, away, y));

  const carving = [
    [half * 0.92, top + roof * 0.12],
    [half * 0.8, top + roof * 0.42],
    [0, top + roof * 1.02],
    [-half * 0.8, top + roof * 0.42],
    [-half * 0.92, top + roof * 0.12],
  ].map(([away, y]) => frame.spot(place * 1.004 + Math.sign(place) * 0.3, away, y));

  mesh.face(flame, inside, { skin: gold, part: 0.04 });
  mesh.face(carving, inside, { skin: stoneDark, part: 0.04 });
  mesh.face(door, inside, { skin: rockDark, part: 0 });
}

export function addHall(mesh, frame, { from, upto, half, low, wall, roof, gables = true }) {
  const top = low + wall;
  const line = [[half, low, stone], ...roofLine(half, top, roof), [-half, top, stone]];
  extrude(mesh, frame, { from, upto, core: [0, low + wall], line: [...line, [-half, low, stone]] });

  if (gables) {
    const middle = (from + upto) / 2;
    const centered = { spot: (place, away, y) => frame.spot(place + middle, away, y) };
    const look = { half, low, wall, roof };
    addGable(mesh, centered, { ...look, place: upto - middle });
    addGable(mesh, centered, { ...look, place: from - middle });
  }
}

// `rim` leaves the floor open but for so many metres: there the land shows, with the shadows on it.
export function addTerrace(mesh, block) {
  const { halfX, halfZ, low, high, lean = 0, skin = stone, x = 0, rim } = block;
  const tall = high - low;
  const ring = (y, inset) => moved(square(y, halfX - inset, halfZ - inset), x, 0);
  const rings = [
    ring(low, -1.2),
    ring(low + tall * 0.16, -1.2),
    ring(low + tall * 0.24, lean * 0.24),
    ring(low + tall * 0.78, lean * 0.78),
    ring(low + tall * 0.86, lean - 1.4),
    ring(high, lean - 1.4),
  ];
  mesh.loft(rings, [skin, gold, skin, gold, skin], 0);

  if (rim) {
    const below = moved(square(high - 1, halfX - rim, halfZ - rim), x, 0);
    mesh.loft([rings[5], ring(high, lean + rim), below], [skin, skin], 0.02);
  } else {
    mesh.face(rings[5], [x, low - 50, 0], { skin, part: -0.04 });
  }
}

export function addStairs(mesh, frame, { place = 0, half, low, high, foot, head, bands = 7 }) {
  const core = [(foot + head) / 2, low - 30];
  const side = { spot: (along, away, y) => frame.spot(place + along, away, y) };
  const line = Array.from({ length: bands * 2 + 1 }, (_, i) => {
    const share = Math.ceil(i / 2) / bands;
    const climbed = Math.floor(i / 2) / bands;

    return [foot + (head - foot) * climbed, low + (high - low) * share, i % 2 ? gold : stoneDark];
  });
  extrude(mesh, side, { from: -half, upto: half, line, core });

  for (const edge of [-1, 1]) {
    const rail = edge * (half + 1.1);
    const curb = [
      [foot + 1, low, stone],
      [foot + 1, low + 3, stone],
      [head, high + 3, stone],
    ];
    extrude(mesh, side, { from: rail - 1.1, upto: rail + 1.1, line: curb, core });
    const ends = [
      side.spot(rail - 1.1, foot + 1, low),
      side.spot(rail - 1.1, foot + 1, low + 3),
      side.spot(rail - 1.1, head, high + 3),
      side.spot(rail - 1.1, head, low),
    ];
    mesh.face(ends, side.spot(rail, 0, low), { skin: stone, part: 0 });
  }
}
