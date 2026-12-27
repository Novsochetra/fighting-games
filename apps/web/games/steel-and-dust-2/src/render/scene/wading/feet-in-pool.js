import { POOL_LEVEL, standsInWater } from '../../../data/missions/moats.js';
import { wadeColors } from '../pool-colors.js';
import { drawLikeness, drawPush, drawRing, drawTread } from './water-marks.js';

// how wide a body is where the water meets it: on his feet, and lying in it
const [STANDING, LYING] = [9, 30];
const ON_THE_GROUND = new Set(['ko', 'down', 'getup']);
// how far round him the picture may reach
const REACH = 160;
// slower than this he stands
const SLOW = 0.3;

const IDLE_TICKS = 110;
const IDLE_STEPS = 13;
const STRIDE_TICKS = 26;
const STRIDE_STEPS = 15;
// a splash is told in steps of a gait, and one step is this many ticks
const SPLASH_STEP = 3;

const cycle = (ticks, span) => ((ticks % span) + span) % span;

const isGoing = ({ vx }) => Math.abs(vx) >= SLOW;

// a ring stays where the foot came down while he goes on
function ringsOf(fighter, wide) {
  if (!isGoing(fighter)) {
    return { x: fighter.x, age: (cycle(fighter.animTime, IDLE_TICKS) / IDLE_TICKS) * IDLE_STEPS };
  }

  const since = cycle(fighter.animTime, STRIDE_TICKS);
  const age = (since / STRIDE_TICKS) * STRIDE_STEPS;

  return { x: fighter.x - fighter.vx * since + Math.sign(fighter.vx) * (wide / 2), age };
}

function drawMarks(context, { fighter, mission, tick }) {
  const wide = Math.round((ON_THE_GROUND.has(fighter.state) ? LYING : STANDING) * fighter.scale);
  const pool = { left: fighter.x - REACH, right: fighter.x + REACH, row: POOL_LEVEL };
  const water = { context, pool, colors: wadeColors(mission.theme, fighter.x) };
  const { x, age } = ringsOf(fighter, wide);

  drawLikeness(water, { x: fighter.x, wide: wide - 2, tick });
  drawRing(water, { x, wide, age });
  if (isGoing(fighter)) {
    drawPush(water, { x: fighter.x, wide, way: Math.sign(fighter.vx) });
  }

  drawTread(water, {
    x: fighter.x,
    wide,
    age: (fighter.animTime - fighter.landedAt) / SPLASH_STEP,
  });
}

export function drawInPool(painter, { fighter, mission, floor, tick }, draw) {
  if (!standsInWater(mission, { x: fighter.x, floor })) {
    draw();

    return;
  }

  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(fighter.x - REACH, POOL_LEVEL - REACH * 2, REACH * 2, REACH * 2);
  context.clip();
  draw();
  context.restore();

  if (!fighter.airborne) {
    drawMarks(context, { fighter, mission, tick });
  }
}
