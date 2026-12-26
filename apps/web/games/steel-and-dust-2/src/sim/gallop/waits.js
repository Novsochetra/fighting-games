import { HOLDS, WAITS } from '../../data/gallop-boarding.js';
import { nudge } from '../fighters/terrain-motion.js';
import { stepAt } from './poses.js';

const STANDS = new Set(['idle', 'attack']);

// what a raider shows as he waits, from strips he has anyway; null for a kind with no loop, whose own
// idle serves
export function waitingPose(kind, time) {
  const loop = WAITS[kind];
  if (!loop) {
    return null;
  }

  const whole = loop.reduce((sum, { ticks }) => sum + ticks, 0);

  return stepAt(loop, time % whole).step.pose;
}

const isOn = ({ x, y, width }, raider) =>
  raider.y === y && raider.x >= x && raider.x <= x + width && !raider.airborne;

// how far past the spot where both his feet are on the pole he has come, to either side
const pastPole = ({ x, width }, raider) =>
  Math.max(0, x + HOLDS.feet - raider.x) - Math.max(0, raider.x - (x + width - HOLDS.feet));

// thrown or pushed to an end of the thatch he takes a step back in, so neither foot hangs in the air
function stepIn(game, roof, raider) {
  const away = pastPole(roof, raider);
  if (away && STANDS.has(raider.state)) {
    nudge(game.terrain, raider, Math.sign(away) * Math.min(HOLDS.steps, Math.abs(away)));
  }
}

export function updateWaits(game, { roofs: [roof] }) {
  for (const raider of game.fighters.filter(({ kind }) => WAITS[kind])) {
    raider.waits = raider.state === 'idle' ? waitingPose(raider.kind, game.tickCount) : null;
    if (isOn(roof, raider)) {
      stepIn(game, roof, raider);
    }
  }
}
