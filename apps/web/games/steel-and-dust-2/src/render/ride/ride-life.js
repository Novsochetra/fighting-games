import { RENDER_SCALE, VIEW_WIDTH } from '../../config.js';
import { riderDrift, riderFloor } from '../../sim/stage/ride-motion.js';
import { drawAmbient } from '../scene/ambient/index.js';
import { scenePalette } from '../scene/scene-palette.js';
import { drawFallGrains } from './fall-grains.js';
import { lightLeft } from './open-day.js';

const MOTES = 14;
const TRAIL = 70;
const LEAVES_FROM = 0.66;
const DAYLIGHT_FROM = 0.66;
const HOLE_LIGHT_UNTIL = 0.33;
const STREAKS = 6;
const OVAL_STEP = 4;
const DAYLIGHT_ROWS = 48;

const carrierLeft = (ride) => ride.carrier.x - ride.to.cameraX + riderDrift(ride);

// motes of the lift's own amber trail away under its deck as it climbs
function drawTrail(painter, { ride, colors }) {
  const left = carrierLeft(ride);
  const under = riderFloor(ride) + 48;
  for (let i = 0; i < MOTES; i++) {
    const age = (ride.time * 1.5 + i * 17) % TRAIL;
    const x = left + ((i * 23) % ride.carrier.width) + Math.round(Math.sin(ride.time / 12 + i) * 2);
    painter.alpha(0.9 * (1 - age / TRAIL)).use(i % 2 ? colors.glow : colors.core);
    painter.rect(x, under + Math.round(age), 2, 2);
  }

  painter.alpha(1);
}

// a soft oval of light in steps: rows of a few pixels, each narrower and fainter toward the rim
function drawOval(painter, { middle, centreY, halfWidth, halfHeight, strength }) {
  for (let dy = -halfHeight; dy < halfHeight; dy += OVAL_STEP) {
    const share = Math.abs(dy + OVAL_STEP / 2) / halfHeight;
    const half = Math.round(halfWidth * Math.sqrt(Math.max(0, 1 - share * share)));
    painter
      .alpha(strength * (1 - share * 0.7))
      .rect(middle - half, centreY + dy, half * 2, OVAL_STEP);
  }
}

// the lotus on the deck glows on the heroes standing over it
function drawDeckGlow(painter, { ride, colors }) {
  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'lighter';

  const middle = Math.round(carrierLeft(ride) + ride.carrier.width / 2);
  const deck = riderFloor(ride);
  const breath = 0.16 + 0.05 * Math.sin(ride.time / 14);
  painter.use(colors.glow);
  drawOval(painter, {
    middle,
    centreY: deck - 20,
    halfWidth: 40,
    halfHeight: 28,
    strength: breath,
  });

  painter.use(colors.core);
  drawOval(painter, { middle, centreY: deck, halfWidth: 26, halfHeight: 6, strength: 0.14 });

  context.restore();
  painter.alpha(1);
}

// a ride's `daylight` names a colour of its own, or the stretch it pales over (open-day.js)
const daylightOf = ({ daylight }, colors) =>
  typeof daylight === 'string' ? { ink: colors[daylight] } : { ink: colors.core, pales: daylight };

// daylight grows from the top of the screen as the lift nears the roof, row by row, its rows
// broken into a checker where they meet so no band edge shows, but whole where it `pales` into a
// sky, on whose flat blue a checker shows as dots
function drawDaylight(painter, { ink, progress, pales }) {
  const grown = (progress - DAYLIGHT_FROM) / (1 - DAYLIGHT_FROM);
  const share = grown * lightLeft(pales, progress);
  if (share <= 0) {
    return;
  }

  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'lighter';

  painter.use(ink);
  for (let y = 0; y < DAYLIGHT_ROWS; y += 2) {
    painter.alpha(0.16 * share * (1 - y / DAYLIGHT_ROWS)).rect(0, y, VIEW_WIDTH, pales ? 2 : 1);
    for (let x = (y >> 1) % 2; x < VIEW_WIDTH && !pales; x += 2) {
      painter.rect(x, y + 1, 1, 1);
    }
  }

  context.restore();
  painter.alpha(1);
}

// in the last of a climb the leaves of the zone ahead start to fall past the heroes
function drawLeaves(painter, { scene, ride, progress }) {
  const index = scene.game.stage.zoneIndex + 1;
  const zone = scene.mission.zones[index];
  const effects = scene.backdrop.zoneScenes?.byName[zone?.scene]?.ambient ?? [];
  const leaves = effects.filter((effect) => effect.kind === 'leaves');
  if (!leaves.length || progress < LEAVES_FROM) {
    return;
  }

  const cameraX = ride.to.cameraX - zone.left;
  const colors = scenePalette(scene.theme).ambient;

  const { context } = painter;
  context.globalAlpha = (progress - LEAVES_FROM) / (1 - LEAVES_FROM);
  drawAmbient(painter, {
    effects: leaves,
    plane: 'front',
    tick: scene.game.tickCount,
    cameraX,
    colors,
  });
  context.globalAlpha = 1;
}

function drawStreaks(painter, { left, right, feet, time }) {
  for (let i = 0; i < STREAKS; i++) {
    const x = i % 2 ? left - 10 - i * 3 : right + 6 + i * 3;
    const y = feet - 60 + ((time * 9 + i * 41) % 120);
    painter.alpha(0.5).rect(x, y, 1, 10 + (i % 3) * 4);
  }
}

// falling, dust streaks up past the heroes (in `grains` where the ride's art asks for that), and for the first of the way
// the daylight of the hole they fell through follows them down
function drawFallLife(painter, { ride, colors, progress, art }) {
  const left = carrierLeft(ride);
  const feet = riderFloor(ride);
  const drawDust = art?.grains ? drawFallGrains : drawStreaks;
  painter.use(colors.dust);
  drawDust(painter, { left, right: left + ride.carrier.width, feet, time: ride.time, colors });

  const share = 1 - progress / HOLE_LIGHT_UNTIL;
  if (share > 0 && art?.holeLight !== false) {
    const { context } = painter;
    context.save();
    context.globalCompositeOperation = 'lighter';
    painter
      .alpha(0.18 * share)
      .use(colors.core)
      .rect(left - 4, 0, ride.carrier.width + 8, feet);
    context.restore();
  }

  painter.alpha(1);
}

export function drawRideLife(painter, { scene, ride, art = null, progress, colors }) {
  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  if (ride.kind === 'lift') {
    // a lift hauled up by ropes glows with no lotus, so it asks for none (`lotus`), and one that
    // comes up under its own painted sky asks for no `daylight` either, or names its own among the
    // ride's colors
    if (art?.lotus !== false) {
      drawTrail(painter, { ride, colors });
    }

    drawLeaves(painter, { scene, ride, progress });
    if (art?.daylight !== false) {
      drawDaylight(painter, { progress, ...daylightOf(art ?? {}, colors) });
    }
  } else if (ride.time >= ride.brace) {
    drawFallLife(painter, { ride, colors, progress, art });
  }
}

export function drawUnderRiders(painter, { ride, art = null, colors }) {
  if (ride.kind === 'lift' && art?.lotus !== false) {
    drawDeckGlow(painter, { ride, colors });
  }
}
