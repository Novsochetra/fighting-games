import { shareOver } from '../../../lib/math.js';
import { CORONA_FRAMES } from './corona-shape.js';
import { drawCentred } from './pixel-runs.js';
import { biteOf } from './sun-phase.js';
import {
  coronaPicture,
  flareStep,
  glowPicture,
  phaseStep,
  sunPicture,
  warmCrown,
} from './sun-pictures.js';
import { beadAt } from './sun-shape.js';

const FRAME_TICKS = 14;
const FLARE_TICKS = 44;
// the crown shows only as the last of the light goes, and thins out as the first comes back
const CROWN = [0.93, 0.975];
// its pictures are made from this much of the bite on, one every few ticks
const WARM = { from: 0.4, every: 6 };
// the last bead of light stands at the edge of the disc, and so does the first
const BEAD = { from: 0.955, to: 0.988 };

export function flareOf(game) {
  const age = game.tickCount - (game.stage?.sunFlareAt ?? -Infinity);
  if (age < 0 || age >= FLARE_TICKS) {
    return 1;
  }

  const swell = age < 8 ? age / 8 : 1 - (age - 8) / (FLARE_TICKS - 8);

  return flareStep(swell);
}

function drawCrown(context, eclipse, { sun, tick, flare, share, colors }) {
  const frame = Math.floor(tick / FRAME_TICKS) % CORONA_FRAMES;
  context.globalAlpha = share;
  drawCentred(context, coronaPicture(eclipse, { radius: sun.radius, frame, flare, colors }), sun);
  context.globalAlpha = 1;
}

function drawBead(context, { sun, phase, tick, colors }) {
  const spot = beadAt(phase, sun.radius);
  const [x, y] = [sun.x + spot.x, sun.y + spot.y];
  const reach = 7 + Math.round(Math.sin(tick * 0.09) * 1.5);
  const bar = (tone, [left, top, width, height]) => {
    context.fillStyle = colors.bead[tone];
    context.fillRect(x + left, y + top, width, height);
  };

  bar(2, [-reach, 0, reach * 2 + 1, 1]);
  bar(2, [0, -reach, 1, reach * 2 + 1]);
  bar(2, [-3, -2, 7, 5]);
  bar(2, [-2, -3, 5, 7]);

  bar(1, [-4, 0, 9, 1]);
  bar(1, [0, -4, 1, 9]);
  bar(1, [-2, -1, 5, 3]);
  bar(1, [-1, -2, 3, 5]);

  bar(0, [-1, -1, 3, 3]);
}

const hasBead = (phase) => {
  const bite = biteOf(phase);

  return bite >= BEAD.from && bite <= BEAD.to;
};

export function drawSun(context, eclipse, { game, phase, colors }) {
  const { sun } = eclipse;
  const step = phaseStep(phase);
  const look = { radius: sun.radius, phase: step, colors };

  context.save();
  context.globalCompositeOperation = 'screen';
  drawCentred(context, glowPicture(eclipse, look), sun);
  context.restore();

  if (biteOf(phase) > WARM.from && game.tickCount % WARM.every === 0) {
    warmCrown(eclipse, look);
  }

  const share = shareOver(CROWN, biteOf(phase));
  if (share > 0) {
    drawCrown(context, eclipse, { sun, tick: game.tickCount, flare: flareOf(game), share, colors });
  }

  drawCentred(context, sunPicture(eclipse, look), sun);
  if (hasBead(phase)) {
    drawBead(context, { sun, phase, tick: game.tickCount, colors });
  }
}
