import { WALL_SOLDIER_COLORS as COLORS } from '../../art/wall-soldier-colors.js';
import { DRUM } from '../../data/wall-soldiers.js';
import { lerp } from '../../lib/math.js';

// rings of sound run out from the drum's skin, one after the other, whole near it and then two arcs
// that travel on along the road as far as the beat is heard
const RINGS = [0, 6, 12];
const LASTS = 40;
const TALL = 26;
const SKIN = { ahead: 6, up: 17 };
const FIRST = 8;

function drawRing(painter, { x, y, radius }) {
  const tall = Math.min(TALL, radius);
  let before = Math.round(Math.sqrt(radius ** 2 - tall ** 2));

  for (let row = tall; row >= 0; row--) {
    const out = Math.round(Math.sqrt(radius ** 2 - row ** 2));
    const long = Math.max(1, out - before);
    for (const line of row ? [y - row, y + row] : [y]) {
      painter.rect(x - out, line, long, 1).rect(x + out - long, line, long, 1);
    }

    before = out;
  }
}

function drawBeat(painter, { drummer, tick }) {
  const { x, y, facing, beatAt, state } = drummer;
  if (beatAt === undefined || state === 'ko') {
    return;
  }

  const skin = { x: Math.round(x + facing * SKIN.ahead), y: Math.round(y - SKIN.up) };
  for (const later of RINGS) {
    const age = tick - beatAt - later;
    if (age >= 0 && age < LASTS) {
      const share = age / LASTS;
      const radius = Math.round(lerp(FIRST, DRUM.reach, share));
      painter.use(later ? COLORS.beat : COLORS.hot).alpha((1 - share) * (later ? 0.7 : 1));
      drawRing(painter, { ...skin, radius });
      if (!later) {
        drawRing(painter, { ...skin, radius: radius - 1 });
      }
    }
  }

  painter.alpha(1);
}

export function drawBeats(painter, game) {
  for (const fighter of game.fighters) {
    if (fighter.def.drums) {
      drawBeat(painter, { drummer: fighter, tick: game.tickCount });
    }
  }
}
