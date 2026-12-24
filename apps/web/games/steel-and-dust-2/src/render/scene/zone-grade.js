import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { rideProgress } from '../../sim/stage/ride-motion.js';
import { drawStamped } from '../stamps.js';
import { sceneSpan } from './zone-scenes.js';
import { turnShare } from './boss-turn.js';
import { daybreakShare } from './daybreak.js';

// a zone's grade (`grade` in its scene: `multiply` and `sun`, each [colour name, alpha], the
// colour from its theme's `grade` palette) lies over the whole picture under the HUD: a wash that
// darkens it, and the low sun's glow along the screen's right edge, or its left (`sun`'s third
// entry, 'left'), strongest a little above the middle. Walking on along a road the next zone's fades in over its last half screen, and a ride
// fades from the zone left to the zone ahead. A grade may darken further once the boss of the zone
// the heroes are in turns (`phaseTwo`, a grade of its own, fading in over a second as the boss
// falls under its kit's `phaseTwo.below` share of health)
const FADE = VIEW_WIDTH / 2;
const SUN_WIDTH = 180;
const SUN_STEP = 12;
const SUN_ROWS = [
  [0, 60, 0.5],
  [60, 130, 1],
  [130, VIEW_HEIGHT, 0.5],
];

function weights(game, { mission, cameraX, byName }) {
  const ride = game.stage?.exit?.phase === 'ride' ? game.stage.exit : null;
  if (ride) {
    const progress = rideProgress(ride);

    return [
      [game.stage.zoneIndex, 1 - progress],
      [game.stage.zoneIndex + 1, progress],
    ];
  }

  const middle = cameraX + VIEW_WIDTH / 2;
  const spans = mission.zones.map((_, index) => sceneSpan(mission, index));
  const found = spans.findIndex((span) => middle < span.to);
  const index = found < 0 ? spans.length - 1 : found;
  const fade = byName[mission.zones[index]?.scene]?.grade?.fadeOver ?? FADE;
  const next = clamp((middle - (spans[index].to - fade)) / fade, 0, 1);

  return [
    [index, 1 - next],
    [index + 1, next],
  ];
}

function drawSun({ context }, { color, alpha, side }) {
  context.fillStyle = color;
  for (let x = 0; x < SUN_WIDTH; x += SUN_STEP) {
    const share = 1 - x / SUN_WIDTH;
    const left = side === 'left' ? x : VIEW_WIDTH - x - SUN_STEP;
    for (const [top, bottom, strength] of SUN_ROWS) {
      context.globalAlpha = alpha * share * share * strength;
      context.fillRect(left, top, SUN_STEP, bottom - top);
    }
  }
}

// over a smooth sky the steps of that glow show as squares: a grade may ask for one round fall of
// light instead (`sun`'s fourth entry, 'round')
const SUN_REACH = 236;
const SUN_MIDDLE = 95;

function drawRoundSun(painter, { color, alpha, side }) {
  painter.context.globalAlpha = alpha;

  // made once: a gradient made and filled anew every frame doubled the work of a phone's GPU
  const isLeft = side === 'left';
  drawStamped(painter, {
    key: `sun|${color}|${side}`,
    x: isLeft ? 0 : VIEW_WIDTH - SUN_REACH,
    y: 0,
    width: SUN_REACH,
    height: VIEW_HEIGHT,
    resolution: RENDER_SCALE,

    draw: (context, x, y) => {
      const middle = [isLeft ? x : x + SUN_REACH, y + SUN_MIDDLE];
      const glow = context.createRadialGradient(...middle, 0, ...middle, SUN_REACH);
      glow.addColorStop(0, color);
      glow.addColorStop(0.5, `${color}50`);
      glow.addColorStop(1, `${color}00`);

      context.fillStyle = glow;
      context.fillRect(x, y, SUN_REACH, VIEW_HEIGHT);
    },
  });
}

function drawOne(painter, { grade, colors, weight }) {
  const { context } = painter;
  const { multiply } = grade;
  if (multiply && colors[multiply[0]]) {
    context.globalCompositeOperation = 'multiply';
    context.globalAlpha = multiply[1] * weight;
    context.fillStyle = colors[multiply[0]];
    context.fillRect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  }

  // full daylight lifts the shadows as well as warming them (`lift`, a screen wash)
  const { lift } = grade;
  if (lift && colors[lift[0]]) {
    context.globalCompositeOperation = 'screen';
    context.globalAlpha = lift[1] * weight;
    context.fillStyle = colors[lift[0]];
    context.fillRect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  }

  const { sun } = grade;
  if (sun && colors[sun[0]]) {
    context.globalCompositeOperation = 'lighter';
    const drawGlow = sun[3] === 'round' ? drawRoundSun : drawSun;
    drawGlow(painter, { color: colors[sun[0]], alpha: sun[1] * weight, side: sun[2] });
  }
}

// the zone the heroes are in shows its phase-two grade as its boss turns, in place of its own
function withTurn(graded, { game, turn }) {
  return graded.flatMap((entry) => {
    const { grade, weight, index } = entry;
    if (!grade.phaseTwo || index !== game.stage.zoneIndex || turn <= 0) {
      return [entry];
    }

    return [
      { grade, weight: weight * (1 - turn) },
      { grade: grade.phaseTwo, weight: weight * turn },
    ];
  });
}

function withDaybreak(graded, { game, byName, mission }) {
  return graded.flatMap((entry) => {
    const daybreak = byName[mission.zones[entry.index]?.scene]?.daybreak;
    const share = daybreakShare(game, daybreak);
    if (share <= 0) {
      return [entry];
    }

    return [
      { ...entry, weight: entry.weight * (1 - share) },
      { grade: daybreak.grade, weight: entry.weight * share },
    ];
  });
}

const fadeTints = (graded) =>
  graded
    .filter(({ grade, weight }) => grade.fadeTint && weight < 1)
    .map(({ grade, weight }) => ({ grade: { multiply: grade.fadeTint }, weight: 1 - weight }));

export function drawZoneGrade(painter, { game, mission, backdrop, cameraX }) {
  const colors = PAINTED_THEMES[mission.theme]?.grade;
  const byName = backdrop?.zoneScenes?.byName;
  if (!colors || !byName) {
    return;
  }

  const graded = weights(game, { mission, cameraX, byName })
    .map(([index, weight]) => ({
      grade: byName[mission.zones[index]?.scene]?.grade,
      weight,
      index,
    }))
    .filter(({ grade, weight }) => grade && weight > 0);
  const broken = withDaybreak(graded, { game, byName, mission });
  const turned = [...withTurn(broken, { game, turn: turnShare(game) }), ...fadeTints(graded)];

  const { context } = painter;
  context.save();
  turned
    .filter(({ weight }) => weight > 0)
    .forEach(({ grade, weight }) => drawOne(painter, { grade, colors, weight }));

  context.restore();
}
