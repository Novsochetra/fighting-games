import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { rideProgress } from '../../sim/stage/ride-motion.js';
import { sceneSpan } from './zone-scenes.js';
import { clearedShare, turnShare } from './boss-turn.js';
import { daybreakShare } from './daybreak.js';
import { drawSun } from './zone-sun.js';

// a zone's grade (`grade` in its scene: `multiply` and `sun`, each [colour name, alpha], the
// colour from its theme's `grade` palette) lies over the whole picture under the HUD: a wash that
// darkens it, and the low sun's glow along the screen's right edge, or its left (`sun`'s third
// entry, 'left'; zone-sun.js). Walking on along a road the next zone's fades in over its last half
// screen, and a ride fades from the zone left to the zone ahead. A grade may darken further once the
// boss of the zone the heroes are in turns (`phaseTwo`, a grade of its own, fading in over a second as
// the boss falls under its kit's `phaseTwo.below` share of health), and clear again as he bows
// (`clearsAtBow`) where he stays in it as stone
const FADE = VIEW_WIDTH / 2;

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
    drawSun(painter, grade, { color: colors[sun[0]], alpha: sun[1] * weight });
  }
}

// the zone the heroes are in shows its phase-two grade as its boss turns, in place of its own
function withTurn(graded, { game, turn: turned }) {
  return graded.flatMap((entry) => {
    const { grade, weight, index } = entry;
    if (!grade.phaseTwo || index !== game.stage.zoneIndex || turned <= 0) {
      return [entry];
    }

    const turn = grade.phaseTwo.clearsAtBow ? turned * (1 - clearedShare(game.boss)) : turned;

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
    if (share <= 0 || !daybreak.grade) {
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
