import { defineMove } from '../../moves/define-move.js';
import {
  BOMBS,
  BOMB_AT,
  CHARGE,
  CRUSH,
  GUN,
  HAMMER,
  LONG_GUN,
  REST,
  RISE,
  SPENT,
  STAND,
  WRATH,
} from '../siege-brute-beats.js';

const ALWAYS = [[0, 999]];

// the Siege Brute's moves strike nothing themselves: each is a few acts, begun `at` a tick of it and `over`
// after so many of their own (sim/bosses/siege-brute/play.js), and goes over into the move named in `then`.
// Its startup is how long its sign is seen before anything can hurt; `opens` is when his core lies bare
function siege(name, { startup, acts, ...extra }) {
  const length = Math.max(...acts.map(({ at = 0, over }) => at + over)) + 1;

  return defineMove({
    name,
    frames: [startup, length - startup, 0],
    damage: 0,
    hitbox: null,
    armor: true,
    quiet: true,
    calm: true,
    whose: 'siegeBrute',
    acts,
    ...extra,
  });
}

const act = (kind, { over }, extra = {}) => ({ kind, over, ...extra });
const gun = (beats) =>
  siege('Belly Gun', { startup: beats.bursts[0], acts: [act('gun', beats, { beats })] });
const bombs = (count) =>
  siege('Tank Bombs', {
    startup: BOMBS.first + BOMB_AT.warn,
    acts: [act('bombs', BOMBS, { count })],
  });
const open = (name, beats) =>
  siege(name, { startup: 1, acts: [act('rest', beats, { beats })], opens: ALWAYS });

// all he has, one after the other: where each act of the last move begins
const CRUSHES = [WRATH.over, WRATH.over + CRUSH.over];
const RAINS = CRUSHES[1] + CRUSH.over;

export const SIEGE_BRUTE_MOVES = {
  siegeRise: siege('Siege Brute', {
    startup: RISE.over,
    acts: [act('rise', RISE)],
    vanish: [0, RISE.stands],
  }),
  siegeStand: siege('Stand', { startup: 1, acts: [act('stand', STAND)] }),
  siegeHammer: siege('Siege Hammer', { startup: HAMMER.lands, acts: [act('hammer', HAMMER)] }),
  siegeGun: gun(GUN),
  siegeLongGun: gun(LONG_GUN),
  siegeCharge: siege('Breach Charge', {
    startup: CHARGE.runs,
    acts: [act('charge', CHARGE)],
    then: 'siegeSpent',
  }),
  siegeBombs: bombs(3),
  siegeMoreBombs: bombs(5),
  siegeCrush: siege('Sky Crush', { startup: CRUSH.lands, acts: [act('crush', CRUSH)] }),
  siegeOverheated: open('Overheated', REST),
  siegeSpent: open('Out of Breath', SPENT),
  siegeWrath: siege('Steam Roar', { startup: WRATH.over, acts: [act('wrath', WRATH)] }),
  siegeFullSiege: siege('Full Siege', {
    startup: CRUSHES[0] + CRUSH.lands,
    acts: [
      act('wrath', WRATH),
      ...CRUSHES.map((at) => act('crush', CRUSH, { at })),
      act('bombs', BOMBS, { at: RAINS, count: 5 }),
    ],
    then: 'siegeOverheated',
    bossUltimate: true,
    calloutUp: 124,
  }),
};
