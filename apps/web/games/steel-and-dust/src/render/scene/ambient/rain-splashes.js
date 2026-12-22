import { VIEW_WIDTH } from '../../../config.js';
import { highestSurfaceAt } from '../../../data/missions/terrain.js';
import { trait } from './motion.js';
import { drawRainRings, openWaterAt } from './rain-rings.js';

const SALT = 41000;
const FRAME_TICKS = 3;
const LIFE = FRAME_TICKS * 2;

export function splashSpots({ effect, tick, cameraX }) {
  const left = Math.max(0, effect.from - cameraX);
  const right = Math.min(VIEW_WIDTH, effect.to - cameraX);
  const slots = Math.max(0, Math.round((effect.count * (right - left)) / VIEW_WIDTH));

  return Array.from({ length: slots }, (_, slot) => {
    const time = tick + slot * 5;
    const drop = Math.floor(time / LIFE);
    const x = Math.floor(left + trait(drop + SALT, slot) * (right - left));

    return { x, frame: Math.floor((time % LIFE) / FRAME_TICKS) };
  });
}

// the dark wet ring is what reads on pale stone
function drawSplash(painter, { x, y, frame, colors }) {
  if (frame === 0) {
    painter
      .use(colors.rain)
      .alpha(1)
      .rect(x, y - 3, 1, 2)
      .rect(x - 1, y - 2, 1, 1)
      .rect(x + 1, y - 2, 1, 1);

    return;
  }

  painter
    .use(colors.rain)
    .alpha(0.9)
    .rect(x - 2, y - 2, 1, 1)
    .rect(x + 2, y - 2, 1, 1);
  painter
    .use(colors.wet ?? colors.rain)
    .alpha(0.45)
    .rect(x - 2, y, 5, 1);
}

export function drawRainSplashes(painter, { effect, tick, cameraX, colors, game }) {
  if (!game?.terrain || game.stage?.exit?.phase === 'ride') {
    return;
  }

  const worldLeft = Math.round(game.camera.x);
  const wet = { rain: colors.rain, wet: colors.trickle?.[1] };
  const spots = splashSpots({ effect, tick, cameraX });
  for (const spot of spots.filter(({ x }) => openWaterAt(game, worldLeft + x) === null)) {
    drawSplash(painter, {
      ...spot,
      y: highestSurfaceAt(game.terrain, worldLeft + spot.x),
      colors: wet,
    });
  }

  drawRainRings(painter, { effect, tick, cameraX, colors, game });
  painter.alpha(1);
}
