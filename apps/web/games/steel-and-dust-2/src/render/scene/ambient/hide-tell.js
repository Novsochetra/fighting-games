import { VIEW_WIDTH } from '../../../config.js';
import { HIDE } from '../../../data/ambush.js';
import { lastOf } from '../../../lib/lists.js';
import { drawFx } from './fx-sprite.js';
import { BODY, drawHat, drawShoulders } from './hide-tell-man.js';

const BURST_TICKS = 16;
// under a cover that comes to a point he stands behind it (`part: 'man'`, on the plane behind the
// road): this much lower, so its tip hides the middle of his hat, his head broader under it where the
// light of the sky is round it, and his back going on down behind the straw
const SUNK = 5;
const STANDING = [[5, 6], [5, 6], [5, 6], ...BODY.slice(3), ...Array(14).fill(lastOf(BODY))];

function riseOf(share) {
  if (share > 0.75) {
    return 14;
  }

  return share < 0.4 ? 5 : 8;
}

const gathered = (cover) => Math.min(1, cover.hider.ready / HIDE.ready);

function hatSpot({ cover, left, top, tick }) {
  return {
    x: Math.round(left + cover.halfWidth * 0.6),
    y: Math.round(top - riseOf(gathered(cover)) - (Math.floor(tick / 8) % 2)),
  };
}

function drawBehind(painter, spot) {
  const { x, y } = hatSpot(spot);
  const place = { x, y: y + SUNK, colors: spot.colors };

  drawShoulders(painter, { ...place, rows: STANDING });
  drawHat(painter, place);
}

function drawOver(painter, spot) {
  const { x, y } = hatSpot(spot);
  const { context } = painter;

  // the cover hides all of him below its top
  context.save();
  context.beginPath();
  context.rect(0, 0, VIEW_WIDTH, spot.top);
  context.clip();
  if (gathered(spot.cover) > 0.75) {
    drawShoulders(painter, { x, y, colors: spot.colors });
  }

  drawHat(painter, { x, y, colors: spot.colors });
  context.restore();
}

function drawStraw(painter, spot) {
  const { x } = hatSpot(spot);

  painter.use(spot.colors.bird);
  for (let i = 0; i < 3; i++) {
    const fall = (spot.tick * 0.8 + i * 7) % 10;
    painter.alpha(0.6).rect(x - 3 + i * 6, spot.top + Math.round(fall), 1, 1);
  }

  painter.alpha(1);
}

function drawBurst(painter, { sprites, cover, left, top, since }) {
  const share = since / BURST_TICKS;
  const size = Math.round(14 + share * 18);
  for (const side of [-1, 1]) {
    const x = left + cover.halfWidth + side * (6 + share * 14) - size / 2;
    const box = { x, y: top - size * 0.6, width: size, height: size, blend: 'source-over' };
    drawFx(painter, sprites, 'tide-part-3', { ...box, alpha: 0.7 * (1 - share) });
  }
}

// a fleeing tell (the crow) is flushed while he gathers himself, so its tick is not his leap's
const leapTicks = new WeakMap();

function sinceLeap(cover, tick) {
  if (cover.leaper) {
    if (!leapTicks.has(cover.leaper)) {
      leapTicks.set(cover.leaper, tick);
    }

    return tick - leapTicks.get(cover.leaper);
  }

  const struck = cover.flushed && !cover.flushed.tell?.flees;

  return struck ? tick - cover.flushed.tick : BURST_TICKS;
}

// a road without a hat's colors shows no man, only what falls from his cover as he stirs
function drawGathering(painter, { part, ...spot }) {
  if (part === 'man') {
    drawBehind(painter, spot);

    return;
  }

  if (part !== 'straw' && spot.colors.hat) {
    drawOver(painter, spot);
  }

  drawStraw(painter, spot);
}

export function drawHideTell(painter, { tick, colors, game, sprites, effect = {} }) {
  const { part } = effect;

  for (const cover of game?.covers ?? []) {
    const left = cover.x - cover.halfWidth - game.camera.x;
    const top = cover.y - cover.height;
    if (cover.hider?.ready) {
      drawGathering(painter, { part, cover, left, top, tick, colors });
    }

    const since = part === 'man' ? BURST_TICKS : sinceLeap(cover, game.tickCount);
    if (since < BURST_TICKS) {
      drawBurst(painter, { sprites, cover, left, top, since });
    }
  }

  painter.alpha(1);
}
