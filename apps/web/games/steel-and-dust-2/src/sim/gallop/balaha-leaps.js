import { GROUND_Y } from '../../config.js';
import { LEAP_ASHORE, LEAP_HEIGHT } from '../../data/gallop-balaha.js';
import { BALAHA } from '../../data/gallop-run.js';
import { shake } from '../fx/camera-fx.js';
import { stepAt } from './poses.js';
import { addPrint } from './prints.js';

const ticksOf = (steps) => steps.reduce((sum, { ticks }) => sum + ticks, 0);
const first = LEAP_ASHORE.findIndex(({ air }) => air);
const AIR = {
  from: ticksOf(LEAP_ASHORE.slice(0, first)),
  ticks: ticksOf(LEAP_ASHORE.filter(({ air }) => air)),
};
// behind and before his withers, where his hind and his fore legs are
const [HIND, FORE] = [-20, 16];
// the frame of his gallop he goes on from, his hind legs coming in under him
const GOES_ON = 4;

function heightAt(clock) {
  const share = Math.min(1, Math.max(0, clock - AIR.from) / AIR.ticks);
  const bank = (GROUND_Y - BALAHA.waterY) * share;

  return BALAHA.waterY + bank - LEAP_HEIGHT * 4 * share * (1 - share);
}

function leaveWater(game, gallop, horse) {
  const thrown = { x: horse.x + HIND, y: BALAHA.waterY };
  addPrint(gallop, { ...thrown, kind: 'fan' });
  addPrint(gallop, { ...thrown, kind: 'ring' });
  addPrint(gallop, { ...thrown, x: thrown.x + 12, kind: 'spray' });
  game.io.sfx('splash', false, { x: horse.x, vol: 0.6 });
}

// his weight comes down on the stone, and the water in his coat with it
function land(game, gallop, horse) {
  addPrint(gallop, { kind: 'spray', x: horse.x + FORE, y: GROUND_Y });
  shake(game, 2);
  game.io.sfx('hoof', false, { x: horse.x });
}

export function leapAshore({ game, gallop, horse }) {
  const now = stepAt(LEAP_ASHORE, horse.clock - 1);
  if (!now) {
    Object.assign(horse, { mode: 'landed', pose: null, gait: GOES_ON, y: GROUND_Y });

    return;
  }

  const { step, at } = now;
  horse.x += step.on;
  horse.y = heightAt(horse.clock);
  horse.pose = step.pose ?? null;
  horse.gait = step.gait ?? horse.gait;
  if (horse.clock === AIR.from + 1) {
    leaveWater(game, gallop, horse);
  } else if (step.lands && at === 0) {
    land(game, gallop, horse);
  }
}
