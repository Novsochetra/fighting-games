import { KING_COLORS } from '../../../art/king-colors.js';
import { kingSpots } from '../../../data/enemies/pressure-king-spots.js';
import { flicker } from '../../fx/fine-pixels.js';
import { fillBar, fillBolt, shineAt } from '../../fx/whole-pixels.js';

const { heart, glow, light, ember, charge, arc, bolt } = KING_COLORS;
// how big the light of each lamp is as he rests, and how much it grows as he gathers himself
const LAMPS = {
  belly: { size: 15, grows: 9 },
  window: { size: 25, grows: 8 },
  lamp: { size: 12, grows: 11 },
};
const BREATHES = 0.07;
const LEVELS = [0.55, 0.8, 1, 0.8];
const EYES = [
  [
    [-3, 2],
    [-3, -2],
  ],
  [
    [2, 2],
    [2, -2],
  ],
];
const HOLE = 19;
const GLINTS = 9;
const STREAK = { count: 8, far: 14, long: 7 };
const PULSES = 22;

const spotOn = ({ at, boss }, [ahead, up]) => ({ x: at.x + boss.facing * ahead, y: at.y - up });

// gathering for a blow they beat faster and hotter, and under the flood they go white
function inksOf({ white, burns, time }) {
  if (white > 0.5) {
    return { color: arc, core: charge };
  }

  return { color: light, core: burns > 0.7 && (time >> 2) % 2 === 0 ? glow : light };
}

const breathOf = (time) => 0.5 + 0.5 * Math.sin(time * BREATHES);

function shineLamp({ context }, place, { name, spot }) {
  const { duel } = place.boss;
  const { size, grows } = LAMPS[name];
  const strength = LEVELS[(duel.time >> 4) % LEVELS.length] + duel.burns * 0.35 + duel.white * 0.9;
  const wide = size + breathOf(duel.time) * 2 + grows * Math.max(duel.burns, duel.white);
  shineAt(context, { ...spotOn(place, spot), size: wide, ...inksOf(duel), strength });
}

// the small pilot's eyes in the dark of his window, two and two
function shineEyes({ context }, place, { window: [ahead, up] }) {
  const { eyes } = place.boss.duel.lamps;
  for (const [across, down] of EYES.slice(0, eyes).flat()) {
    const { x, y } = spotOn(place, [ahead + across, up + down]);
    context.fillStyle = ember;
    fillBar(context, { x: x - 1, y: y - 1, width: 3, height: 3 });
    context.fillStyle = heart;
    fillBar(context, { x, y, width: 1, height: 1 });
  }

  if (eyes) {
    shineAt(context, { ...spotOn(place, [ahead, up]), size: 9 + eyes * 3, color: light });
  }
}

export function drawLamps(painter, place) {
  const { duel } = place.boss;
  const spots = kingSpots(duel.pose);
  if (duel.lamps === 'none') {
    return;
  }

  if (duel.lamps === 'all') {
    for (const [name, spot] of Object.entries(spots)) {
      shineLamp(painter, place, { name, spot });
    }

    return;
  }

  if (duel.lamps.belly) {
    shineLamp(painter, place, { name: 'belly', spot: spots.belly });
  }

  shineEyes(painter, place, spots);
}

// where a blow counts double: streaks of light run in on the open hole from all round it, and glints on its rim
export function drawOpenWindow({ context }, place) {
  const { duel } = place.boss;
  if (!duel.isOpen) {
    return;
  }

  const { x, y } = spotOn(place, kingSpots(duel.pose).window);
  const share = (duel.time % PULSES) / PULSES;
  const near = HOLE + STREAK.far * (1 - share);
  context.fillStyle = share < 0.5 ? light : glow;
  for (let i = 0; i < STREAK.count; i++) {
    const angle = ((i + 0.5) / STREAK.count) * Math.PI * 2;
    const pointAt = (out) => ({ x: x + Math.cos(angle) * out, y: y + Math.sin(angle) * out });
    const [from, to] = [pointAt(near + STREAK.long), pointAt(near)];
    fillBolt(context, { ...{ from, to, jags: 1, wide: 0, thick: 2 }, flickers: () => 0.5 });
  }

  glintOnRim(context, { x, y, beat: duel.time >> 2 });
}

function glintOnRim(context, { x, y, beat }) {
  context.fillStyle = bolt;
  for (let i = 0; i < GLINTS; i++) {
    if (flicker(i, beat) > 0.45) {
      continue;
    }

    const angle = ((i + flicker(i + 9, beat >> 2)) / GLINTS) * Math.PI * 2;
    const [left, top] = [x + Math.cos(angle) * HOLE, y + Math.sin(angle) * HOLE];
    fillBar(context, { x: left - 2, y: top, width: 5 });
    fillBar(context, { x: left, y: top - 2, width: 1, height: 5 });
  }
}
