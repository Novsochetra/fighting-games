import { FX_COLORS } from '../../../art/fx-colors.js';
import { BOAT_DECK_Y, BOAT_KINDS, LAKE } from '../../../data/boats.js';
import { LAKE_SPRITES } from '../../../data/lake-sprites.js';
import { turnOf } from '../../../sim/gallop/loose-animals.js';
import { drawLakeFrame } from '../lake-sprites.js';

const STROKE = 9;
const CHEST = 20;

// the lines he leaves on the water: how far behind his middle, how far down and how long
const TRAIL = [
  [28, 0, 9],
  [38, 2, 7],
  [46, 1, 6],
  [24, 4, 6],
  [52, 4, 8],
];

// his shoulders rise as he pulls and sink as he gathers his legs
const RISES = [1, 0, 1, 2];

const strokeAt = (tick) => Math.floor(tick / STROKE) % 4;
const waterOf = (y) => LAKE.swell - (BOAT_DECK_Y - y);

function drawTrail(painter, { x, y, facing, tick }) {
  painter.use(FX_COLORS.jadeFoam);
  TRAIL.forEach(([back, down, long], i) => {
    const slid = ((tick >> 1) + i * 5) % 12;
    const from = x - facing * (back + slid) - (facing > 0 ? long : 0);
    painter.alpha(0.42 - slid * 0.03).rect(from, y + down, long - (slid >> 2), 1);
  });
  painter.alpha(1);
}

function drawSwimmer(painter, { name, frame, x, y, facing, tick, sheets }) {
  const water = Math.round(waterOf(y)) + RISES[strokeAt(tick)];
  drawLakeFrame(painter.context, sheets, { name, frame, x, y: water, facing });
  drawTrail(painter, { x, y: water, facing, tick });
  const low = Math.floor(tick / STROKE) % 2 ? 5 : 0;
  drawLakeFrame(painter.context, sheets, {
    ...{ name: 'npBowWave', frame: low, facing },
    ...{ x: x + facing * CHEST, y: water + 2 },
  });
}

export function drawTowing(painter, { boats, sheets, tick }) {
  for (const boat of boats) {
    const { puller } = BOAT_KINDS[boat.kind];
    if (puller && !boat.freed) {
      const facing = boat.side > 0 ? -1 : 1;
      const end = facing > 0 ? boat.x + boat.width : boat.x;
      const x = Math.round(end + facing * puller.lead);
      const frame = strokeAt(tick);
      drawSwimmer(painter, { name: puller.name, frame, x, y: boat.y, facing, tick, sheets });
      // held to the lake: its pictures sink with his shoulders, while its end on the raft stays
      drawLakeFrame(painter.context, sheets, {
        name: 'npTow',
        frame,
        x,
        y: waterOf(boat.y),
        facing,
      });
    }
  }
}

const TURNS = LAKE_SPRITES.npBuffaloTurn.frames;

// turning about he is drawn as he was tied, his head coming round first; then he swims off astern
function lookOf(animal, tick) {
  const turned = turnOf(animal);

  return turned < 1
    ? { name: 'npBuffaloTurn', frame: Math.floor(turned * TURNS), facing: animal.facing }
    : { name: 'npBuffalo', frame: strokeAt(tick), facing: -1 };
}

export function drawLoose(painter, { gallop, sheets, tick }) {
  for (const animal of gallop.loose) {
    const { x, y } = animal;
    drawSwimmer(painter, { ...lookOf(animal, tick), x: Math.round(x), y, tick, sheets });
  }
}
