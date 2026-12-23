import { LAMPS } from '../../data/lamps.js';
import { LURE_REACH } from '../../data/lure.js';
import { clamp } from '../../lib/math.js';
import { isYielding } from '../bosses/yield.js';
import { isFightOver } from './loot-time.js';
import { lureNear } from './lure.js';
import { startleFireflies } from './startled-fireflies.js';

const isCourt = ({ turn }) => turn !== undefined;

// `lit` is how much of its flame burns, `troubled` how much of it her light has turned pale,
// `guttered` that it has cried out at that already, and `out` how long it has been out
export const createLamps = (lamps = []) =>
  lamps.map((lamp) => ({
    ...lamp,
    lit: lamp.place === 'gate' ? 0 : 1,
    troubled: 0,
    guttered: false,
    waits: isCourt(lamp) ? LAMPS.courtAfter + lamp.turn * LAMPS.courtEvery : null,
    out: null,
  }));

export const lampOf = (game, { left, place }) =>
  (game?.lamps ?? []).find((lamp) => lamp.left === left && lamp.place === place) ?? null;

export const isCourtLit = (game, { left }) =>
  (game?.lamps ?? []).some((lamp) => isCourt(lamp) && lamp.left === left && lamp.lit > 0);

// how much of a court's light its lamps give: 1 while all burn, where there are none, and once the one over
// the way out is lit
export function courtLight(game, { left }) {
  const lamps = (game?.lamps ?? []).filter((lamp) => isCourt(lamp) && lamp.left === left);
  if (!lamps.length) {
    return 1;
  }

  const gate = lampOf(game, { left, place: 'gate' })?.lit ?? 0;

  return Math.max(gate, lamps.reduce((sum, { lit }) => sum + lit, 0) / lamps.length);
}

// a lamp near her burns low and pale, and it is a while before it trusts its own light again
function takeFright(game, lamp) {
  const near = Math.min(1, lureNear(game, lamp, LURE_REACH.lamps) * 1.6);
  lamp.troubled += clamp(near - lamp.troubled, -LAMPS.relief, LAMPS.fright);

  // her breathing takes her back and forth over any one line, so it is heard once till she has gone
  if (lamp.guttered) {
    lamp.guttered = lamp.troubled > 0 || lureNear(game, lamp, LURE_REACH.leaves) > 0;
  } else if (lamp.troubled >= LAMPS.gutters) {
    lamp.guttered = true;
    game.io.sfx('lampGutter', false, { x: lamp.x });
  }
}

function goOut(game, lamp) {
  if (lamp.waits > 0) {
    lamp.waits--;
    return;
  }

  if (lamp.lit === 1 && lamp.turn === 0) {
    startleFireflies(game, lamp);
  }

  lamp.lit = Math.max(0, lamp.lit - 1 / LAMPS.gutter);
  if (lamp.lit === 0) {
    lamp.out = 0;
    game.io.sfx('lampOut', false, { x: lamp.x });
  }
}

// a boss whose end lights the lamp themselves (`ends`) has a sound of their own for it
const isLitByBoss = ({ boss }) => Boolean(boss?.def.yields?.ends);

function lightGate(game, lamp) {
  if (lamp.lit === 1 || !isFightOver(game) || isYielding(game)) {
    return;
  }

  if (lamp.lit === 0 && !isLitByBoss(game)) {
    game.io.sfx('lampLit', false, { x: lamp.x });
  }

  lamp.lit = Math.min(1, lamp.lit + 1 / LAMPS.kindle);
}

export function updateLamps(game) {
  for (const lamp of game.lamps.filter(({ zone }) => zone === game.stage.zoneIndex)) {
    if (lamp.out !== null) {
      lamp.out++;
    } else if (lamp.place === 'gate') {
      lightGate(game, lamp);
    } else {
      takeFright(game, lamp);
      if (isCourt(lamp)) {
        goOut(game, lamp);
      }
    }
  }
}
