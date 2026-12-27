import { RENDER_SCALE } from '../../config.js';
import { floorBelow } from '../../sim/stage/terrain.js';
import { trait } from '../scene/ambient/motion.js';
import { isDrawable } from './ride-art.js';
import { rideColors } from './ride-colors.js';
import { pathAt } from './stone-path.js';
import { drawStruck, pastTheWall, strikesOf } from './stone-strikes.js';

// the stones of a floor that fell (stone-path.js), each in turns of its own (`spin`, turns of the sheet a tick). One out
// of the floor's core is not seen until the dust is round it (`late`, ticks)
export const stoneAt = (stone, { ride, layout }) => ({
  ...pathAt(stone, ride),
  rising: layout.travel - layout.scroll,
});

// the crumbs a stone leaves behind it: how many at the most, how far over it each comes loose, how far it stays behind before
// it is lost and the next one comes, and how many pixels of that a tick
const MOST_CRUMBS = 3;
const LOOSE = { least: 1, more: 6 };
const LOST = { least: 9, more: 16 };
const SLOWER = { least: 0.25, more: 0.4 };

const between = ({ least, more }, share) => least + more * share;

// each crumb goes its own way, and one stone in every few has none: a row of them under one another would be a dotted line
export function crumbsOf(index, { falling, size }) {
  const count = Math.floor(trait(index, 1) * (MOST_CRUMBS + 1));

  return Array.from({ length: count }, (_, i) => {
    const seed = index * 13 + i;
    const way = between(LOST, trait(seed, 2));
    const behind = falling * between(SLOWER, trait(seed, 3)) + trait(seed, 4) * way;

    return {
      over: Math.round(between(LOOSE, trait(seed, 5)) + (behind % way)),
      aside: Math.round((trait(seed, 6) - 0.5) * 2 * size),
      width: trait(seed, 7) > 0.6 ? 2 : 1,
      shaded: trait(seed, 8) > 0.5,
    };
  });
}

function drawTrail(painter, { x, y, size, colors, index, falling }) {
  const [grain, shade] = [colors.grain ?? colors.dust, colors.grainShade ?? colors.dust];
  for (const { over, aside, width, shaded } of crumbsOf(index, { falling, size })) {
    painter.use(shaded ? shade : grain);
    painter.rect(x + aside, y - size - over, width, 1);
  }
}

function drawStone(painter, { stone, index, sheet, view }) {
  const { ride, terrain, colors } = view;
  const { x, y, rising } = stoneAt(stone, view);
  const floor = floorBelow(terrain, ride.to.cameraX + x, -Infinity) + rising;
  const depth = y + stone.half - floor;
  if (depth >= 0) {
    return;
  }

  const falling = ride.time - ride.brace;
  if (falling < (stone.late ?? 0)) {
    return;
  }

  const { cell, turns, picture } = sheet;
  const turn = (((Math.trunc(falling * stone.spin) + stone.turn) % turns) + turns) % turns;
  if (falling > 8 && !stone.front) {
    drawTrail(painter, { x, y, size: stone.half, colors, index, falling });
  }

  const from = [turn * cell, stone.row * cell, cell, cell];
  painter.context.drawImage(picture.image, ...from, x - cell / 2, y - cell / 2, cell, cell);
}

function drawLeft(painter, { stones, ride, layout, scene }) {
  const { travel, scroll } = layout;
  const struck = strikesOf(stones.each, { ride, travel, terrain: scene.game.terrain });

  painter.context.save();
  painter.context.translate(-ride.to.cameraX, travel - scroll);
  drawStruck(painter.context, { struck, time: ride.time, scene, from: pastTheWall(stones, ride) });
  painter.context.restore();
}

export function drawFloorStones(painter, { art, plane, ride, layout, scene }) {
  const { stones } = art?.breaks ?? {};
  if (!stones || !isDrawable(stones.picture) || ride.time < ride.brace) {
    return;
  }

  const view = { ride, layout, terrain: scene.game.terrain, colors: rideColors(scene.theme) };

  painter.context.save();
  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  if (plane === 'back') {
    drawLeft(painter, { stones, ride, layout, scene });
  }

  stones.each.forEach((stone, index) => {
    if (Boolean(stone.front) === (plane === 'front')) {
      drawStone(painter, { stone: { turn: 0, ...stone }, index, sheet: stones, view });
    }
  });
  painter.context.restore();
}
