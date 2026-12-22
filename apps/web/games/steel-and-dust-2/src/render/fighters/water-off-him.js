import { FX_COLORS } from '../../art/fx-colors.js';
import { hashInt } from '../../lib/math.js';
import { holdsClubHigh } from '../../sim/bosses/yeak-cues.js';

// where the flood runs off him, [ahead, up] in game pixels: the shoulders, elbows, hands and belt of
// a giant standing in it, and the club, arms and crown of one who holds it over his head
const STANDING = [
  [-46, 56],
  [-36, 44],
  [-27, 58],
  [-15, 38],
  [-5, 62],
  [8, 47],
  [19, 57],
  [28, 33],
  [38, 38],
];
const CLUB_HIGH = [
  [-72, 104],
  [-62, 108],
  [-50, 103],
  [-38, 101],
  [-27, 72],
  [-14, 88],
  [2, 94],
  [14, 60],
  [26, 40],
];
// how wide he stands in the water by the causeway; across the flood he is drawn smaller and whole,
// so his shoulders stand higher over the row he is drawn on
const NEAR = 34;
const WHOLE = 120;
const PERIOD = 26;
const FULL = 90;
const PULL = 0.16;

const pointsOf = ({ move, moveTime }) => (holdsClubHigh(move, moveTime) ? CLUB_HIGH : STANDING);

function drawThread(painter, { x, top, line, age }) {
  const [foam, thin, body] = FX_COLORS.floodSpout;
  [0, 3, 6].forEach((late, i) => {
    const time = age - late;
    const y = Math.round(top + 0.4 * time + PULL * time * time);
    if (time < 0 || y >= line) {
      return;
    }

    const tall = 2 + Math.min(5, Math.round(time * 0.4));
    painter.use([foam, thin, body][i]).rect(x, y, 1, Math.min(tall, line - y));
  });
}

export function drawRunOff(painter, { fighter, stand, tick }) {
  const wet = fighter.dripping ?? 0;
  if (wet <= 0) {
    return;
  }

  const share = Math.min(1, wet / FULL);
  const size = stand.half / NEAR;
  pointsOf(fighter).forEach(([ahead, up], i) => {
    for (const turn of [0, 1]) {
      const beat = tick + i * 7 + turn * 13;
      const seed = hashInt(i * 31 + turn * 7 + Math.floor(beat / PERIOD) * 101) % 100;
      if (seed < share * 100) {
        const x = Math.round(stand.x + stand.facing * ahead * size) + (seed % 7) - 3;
        const top = Math.round(stand.y - (up + (1 - size) * WHOLE) * size) + (seed % 5);
        drawThread(painter, { x, top, line: stand.line, age: beat % PERIOD });
      }
    }
  });
}

const TRAIL = 22;

function reachOf({ state, facing, walkDirection = 1 }, side, half) {
  const trails = state === 'walk' && side === -facing * walkDirection;

  return half + (trails ? TRAIL : 0);
}

export function drawFoamCollar(painter, { fighter, stand, tick }) {
  if (fighter.surfacing > fighter.def.surfaces.ticks - 6) {
    return;
  }

  const [foam, thin] = FX_COLORS.floodSpout;
  const beat = tick >> 3;
  const { line, half } = stand;
  const middle = Math.round(stand.x);
  for (const side of [-1, 1]) {
    const reach = reachOf(fighter, side, half);
    for (let out = 0; out <= reach; out++) {
      const seed = hashInt(out * 13 + side * 5 + ((beat + (out >> 3)) % 4) * 97) % 16;
      const share = 1 - out / (reach + 1);
      if (seed < 5 + share * 10) {
        const tall = 1 + (seed % 3 === 0 ? 1 : 0) + (share > 0.4 && seed % 5 === 0 ? 1 : 0);
        painter.use(seed % 4 ? foam : thin).rect(middle + side * out, line - tall, 1, tall);
      }
    }
  }
}
