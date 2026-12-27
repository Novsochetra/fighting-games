import { FX_COLORS } from '../../art/fx-colors.js';
import { fxBetween } from './fx-random.js';

const SAND = FX_COLORS.courtSand;
const CHIPS = FX_COLORS.courtStone;
const GRAINS = 3;
const FLAKES = 7;
// the two streams a gust splits into as it strikes a stone's face: how far up the face each leaves from, how far on (the
// face leans in towards its top), and how fast it goes along (with the gust, or back against it) and up
const STREAMS = [
  { from: [0.55, 1], on: [2, 12], along: [1.4, 3.6], up: [1.8, 3.6] },
  { from: [0, 0.3], on: [-5, 0], along: [-4.2, -1.6], up: [0.1, 1.1] },
];

function leaveFace(game, { x, y, height, way }, { from, on, along, up }) {
  return {
    x: x + way * fxBetween(game, ...on),
    y: y - 2 - height * fxBetween(game, ...from),
    vx: way * fxBetween(game, ...along),
    vy: -fxBetween(game, ...up),
  };
}

function addGrain(game, face, stream) {
  const life = Math.round(fxBetween(game, 16, 30));
  const color = SAND[Math.floor(fxBetween(game, 0, SAND.length))];

  game.particles.push({
    ...{ kind: 'grit', bounced: false, resting: false },
    ...leaveFace(game, face, stream),
    ...{ life, maxLife: 30, color },
  });
}

function addClod(game, face, stream) {
  const { x, y, vx, vy } = leaveFace(game, face, stream);
  const life = Math.round(fxBetween(game, 16, 28));
  const color = SAND[Math.floor(fxBetween(game, 0, 2))];

  game.particles.push({
    ...{ kind: 'dust', x, y, vx: vx * 0.5, vy: vy * 0.45 },
    ...{ life, maxLife: 28, size: 2, color },
  });
}

// one tick of a gust that breaks on the face of a stone (its `x`, its foot `y`, its height), blowing `way`
export function splitSand(game, face) {
  for (const stream of STREAMS) {
    addClod(game, face, stream);
    for (let i = 0; i < GRAINS; i++) {
      addGrain(game, face, stream);
    }
  }
}

export function chipStone(game, { x, y, height, way }) {
  for (let i = 0; i < FLAKES; i++) {
    game.particles.push({
      kind: 'chunk',
      x: x + way * fxBetween(game, 0, 4),
      y: y - height * fxBetween(game, 0.7, 1),
      vx: -way * fxBetween(game, 0.3, 1.8),
      vy: -fxBetween(game, 0.8, 2.4),
      life: 34,
      maxLife: 34,
      color: CHIPS[i % CHIPS.length],
    });
  }
}
