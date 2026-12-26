import { isInOpenPool } from '../../../../sim/bosses/false-naga-places.js';
import { drawFx } from '../fx-sprite.js';

// a body this far down has gone through its ring
const GONE = 34;
const FADES = 10;

// how much of its ring shows, 0 to 1: only while it stands in the lake behind the paving, as the open
// pool has a ring of its own (render/fighters/false-naga-foam.js)
export function wakeShare(game) {
  const boss = game?.boss;
  const { pool } = boss ?? {};
  const isAway = !pool || pool.leap || pool.swim || boss.yielding?.phase === 'rest';
  if (isAway || isInOpenPool(game, boss.x)) {
    return 0;
  }

  return Math.max(0, Math.min(1, (GONE - pool.sunk) / FADES));
}

// the foam round it on the lake, drawn before it is, so it stands in it
export function drawWake(painter, { effect, game, tick, cameraX, zoneLeft = 0, sprites }) {
  const share = wakeShare(game);
  const { frames, period } = effect;
  const name = frames[Math.floor(tick / period) % frames.length];
  const image = sprites?.[name]?.image;
  if (!image || share <= 0) {
    return;
  }

  const x = Math.round(game.boss.x - zoneLeft - cameraX) - (image.width >> 1);
  drawFx(painter, sprites, name, {
    x,
    y: effect.foot - image.height,
    alpha: share,
    blend: 'source-over',
  });
}
