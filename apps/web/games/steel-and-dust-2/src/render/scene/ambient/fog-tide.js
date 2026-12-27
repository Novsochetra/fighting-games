import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { clamp } from '../../../lib/math.js';
import { tideBulge, tideReach } from './fog-tide-shape.js';
import { drawLampDiscs } from './fog-tide-lights.js';
import { drawPartingPuffs } from './fog-tide-partings.js';
import { tideOnWaves } from './fog-tide-waves.js';
import { drawTideBank } from './fog-tide-bank.js';
import { drawStormSides } from './storm-sides.js';

const ROW = 2;
// a thinner edge ahead and out of step, so the front rolls rather than stands as a wall
const EDGES = [
  { lead: 0, alpha: 0.92, phase: 0 },
  { lead: 12, alpha: 0.45, phase: 60 },
];
const SOFT = [
  { width: 6, alpha: 0.35 },
  { width: 6, alpha: 0.65 },
];
const TONGUES = [
  { row: 196, depth: 10, lead: 40 },
  { row: 182, depth: 8, lead: 26 },
  { row: 170, depth: 6, lead: 14 },
];

function drawEdge(painter, { front, tick, body, edge }) {
  for (let y = 0; y < VIEW_HEIGHT; y += ROW) {
    const left = Math.round(front - edge.lead + tideBulge(y, tick + edge.phase));
    let x = left;
    for (const step of SOFT) {
      painter
        .use(body)
        .alpha(edge.alpha * step.alpha)
        .rect(x, y, step.width, ROW);
      x += step.width;
    }

    painter.alpha(edge.alpha).rect(x, y, Math.max(0, VIEW_WIDTH - x), ROW);
  }
}

function drawTongues(painter, { front, tick, body, share }) {
  TONGUES.forEach((tongue, i) => {
    const lead = tongue.lead * share + Math.sin(tick * 0.03 + i * 2) * 4;
    const left = Math.round(front - lead);
    painter
      .use(body)
      .alpha(0.4)
      .rect(left, tongue.row, Math.max(0, front - left), tongue.depth);
  });
}

// darker lobes drifting inside the body, so it reads as fog and not a flat card
const LOBES = [
  { x: 40, y: 40, radius: 38 },
  { x: 130, y: 110, radius: 44 },
  { x: 70, y: 170, radius: 34 },
  { x: 190, y: 60, radius: 30 },
];

function drawLobes(painter, { front, tick, shade }) {
  const width = VIEW_WIDTH - front;
  if (width <= 0) {
    return;
  }

  LOBES.forEach((lobe) => {
    const x = front + 30 + ((((lobe.x - tick * 0.1) % width) + width) % width);
    for (let dy = -lobe.radius; dy < lobe.radius; dy += ROW * 2) {
      const half = Math.round(Math.sqrt(lobe.radius ** 2 - dy ** 2));
      painter
        .use(shade)
        .alpha(0.5)
        .rect(Math.round(x - half), lobe.y + dy, half * 2, ROW * 2);
    }
  });
}

// thins out as its scene's end nears the screen's right edge, before the next scene cuts it off
function fadeAtEnd(effect, cameraX) {
  return effect.ends === undefined ? 1 : clamp((effect.ends - cameraX - VIEW_WIDTH) / 160, 0, 1);
}

function drawDrawnTide(painter, { front, tick, share, colors, effect, cameraX, game }) {
  const [body, shade, amber] = colors;

  drawTongues(painter, { front, tick, body, share });
  EDGES.forEach((edge) => drawEdge(painter, { front, tick, body, edge }));
  drawLobes(painter, { front, tick, shade });
  drawPartingPuffs(painter, { front, game, body });
  drawLampDiscs(painter, { front, effect, cameraX, tick, share, amber });
}

// the title has no waves to follow, so there the tide runs on its own beat (`period`, `offset`); a
// boss's storm (`storm`) comes in from either end as the sim says
export function drawFogTide(painter, { effect, tick, cameraX, colors, game, sprites }) {
  if (effect.storm) {
    drawStormSides(painter, { effect, tick, cameraX, game, sprites });
    return;
  }

  const { share, cover } =
    effect.waves && game
      ? tideOnWaves(effect, { game, tick })
      : { share: tideReach(effect, tick), cover: effect.cover };
  const alpha = fadeAtEnd(effect, cameraX);
  if (share <= 0 || alpha <= 0) {
    return;
  }

  const front = Math.round(VIEW_WIDTH * (1 - clamp(cover, 0, 1) * share));
  const tide = { sprites, front, tick, share, alpha, effect, cameraX, game };
  if (!drawTideBank(painter, tide)) {
    drawDrawnTide(painter, { ...tide, colors: colors.fogTide });
  }

  painter.alpha(1);
}
