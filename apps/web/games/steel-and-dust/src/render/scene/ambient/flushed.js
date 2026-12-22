import { flightPath } from '../../tiles/tile-taking-off.js';
import { drawFx } from './fx-sprite.js';
import { playingFrame } from './playing-frame.js';

// a giant's head breaks the water this far into his rise
const BREAKS_AT = 0.18;
// how long they are seen on the wing, and how long after he is stone again they come back
const FLIGHT = 90;
const COMES_BACK = 70;
const FADE = 18;
const WING = { speed: 2.3, rise: 1.5 };

const seenWithin = (ticks) => (ticks > FLIGHT ? Infinity : ticks);

function homeward({ yielding }) {
  const left = COMES_BACK + FLIGHT - yielding.time;

  return left > 0 ? -seenWithin(left) : null;
}

function away({ surfacing = 0, def }) {
  const since = def.surfaces.ticks * (1 - BREAKS_AT) - Math.max(0, surfacing);

  return since < 0 ? null : seenWithin(since);
}

// ticks on the wing, away over 0 and home again under it; null while they swim, endless while they
// are gone. Read off the giant himself, so a picture taken at any tick finds them where they were
export function sinceFlushed(boss) {
  if (!boss?.def?.surfaces) {
    return null;
  }

  return boss.yielding?.phase === 'rest' ? homeward(boss) : away(boss);
}

// where a bird that swims at `x` is on the wing: up and away from the giant, or the same way back
export function onTheWing(since, { x, bossX }) {
  const side = x < bossX ? -1 : 1;
  const time = Math.abs(since);
  const { across, up } = flightPath(WING, time);

  return {
    across: side * across,
    up,
    direction: since < 0 ? -side : side,
    shown: Math.min(1, (FLIGHT - time) / FADE),
  };
}

// `flies`: its frames on the wing, painted facing right
export function drawOnTheWing(painter, { swimmer, since, place }, air) {
  const name = playingFrame({ frames: swimmer.flies, period: 5 }, air.tick);
  const piece = air.sprites?.[name];
  if (!piece?.ready || !Number.isFinite(since)) {
    return;
  }

  const bossX = air.game.boss.x - (air.zoneLeft ?? 0);
  const { across, up, direction, shown } = onTheWing(since, { x: place.at.x, bossX });
  drawFx(painter, air.sprites, name, {
    x: place.screenX - (piece.image.width >> 1) + across,
    y: place.row - piece.image.height - up,
    alpha: shown,
    blend: 'source-over',
    flip: direction < 0,
  });
}
