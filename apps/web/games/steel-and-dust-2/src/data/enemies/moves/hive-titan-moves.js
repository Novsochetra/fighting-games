import { defineMove } from '../../moves/define-move.js';
import {
  BREATH,
  CLAP,
  DRIFT,
  LIE,
  PALM,
  RINGS,
  RISE,
  STONES,
  STUN,
  SWEEP,
  TIRED,
  WRATH,
  ringsOver,
  stonesOver,
} from '../hive-titan-beats.js';

const RING_COUNT = 3;
const TWO_PALMS_APART = 40;
const PALM_AFTER_SWEEP = 54;
const SWEEP_AFTER_STONES = 30;

const palm = (which, at = 0) => ({ kind: 'palm', which, at, over: PALM.over });
const sweep = (at = 0) => ({ kind: 'sweep', which: 'far', at, over: SWEEP.over });
const stones = (count) => ({ kind: 'stones', count, over: stonesOver(count) });

// the Hive Titan's moves strike nothing themselves: each is a few acts of his head and claws, begun `at` a tick of it
// and `over` after so many of their own (sim/bosses/hive-titan/play.js), and goes over into the move named in
// `then`. Its startup is how long its sign is seen before anything can hurt
function hiveTitan(name, { startup, acts, ...extra }) {
  const length = Math.max(...acts.map(({ at = 0, over }) => at + over)) + 1;

  return defineMove({
    name,
    frames: [startup, length - startup, 0],
    damage: 0,
    hitbox: null,
    armor: true,
    quiet: true,
    whose: 'hiveTitan',
    acts,
    ...extra,
  });
}

// what follows a blow of his, when he takes double: he only lies there and `rests`
const rest = (name, act, extra = {}) =>
  hiveTitan(name, { startup: 1, acts: [act], exposed: true, ...extra });

export const HIVE_TITAN_MOVES = {
  hiveTitanRise: hiveTitan('Hive Titan', {
    startup: RISE.over,
    acts: [{ kind: 'rise', over: RISE.over }],
    deaf: true,
  }),
  hiveTitanDrift: hiveTitan('Drift', { startup: 1, acts: [{ kind: 'drift', over: DRIFT.over }] }),
  hiveTitanPalm: hiveTitan('Piston Claw', {
    startup: PALM.land,
    acts: [palm('near')],
    then: 'hiveTitanLie',
  }),
  hiveTitanSweep: hiveTitan('Raking Claw', {
    startup: SWEEP.rush,
    acts: [sweep()],
    then: 'hiveTitanLie',
  }),
  hiveTitanClap: hiveTitan('Vice Grip', {
    startup: CLAP.rush,
    acts: [{ kind: 'clap', over: CLAP.over }],
    then: 'hiveTitanLie',
  }),
  hiveTitanBreath: hiveTitan('Sun Eater', {
    startup: BREATH.pull,
    acts: [{ kind: 'breath', over: BREATH.over }],
    then: 'hiveTitanTired',
  }),
  hiveTitanStones: hiveTitan('Black Suns', { startup: STONES.spit, acts: [stones(4)] }),
  hiveTitanLie: rest('Open Core', { kind: 'lie', over: LIE.over }, { rests: true }),
  hiveTitanTired: rest('Overheated', { kind: 'tired', over: TIRED.over }),
  hiveTitanStunned: rest('Short Circuit', { kind: 'stun', over: STUN.over }, { deaf: true }),
  hiveTitanWrath: hiveTitan('Overload', {
    startup: WRATH.over,
    acts: [{ kind: 'wrath', over: WRATH.over }],
    deaf: true,
  }),
  hiveTitanTwoPalms: hiveTitan('Two Pistons', {
    startup: PALM.land,
    acts: [palm('near'), palm('other', TWO_PALMS_APART)],
    then: 'hiveTitanLie',
  }),
  hiveTitanSweepAndPalm: hiveTitan('Rake and Piston', {
    startup: SWEEP.rush,
    acts: [sweep(), palm('other', PALM_AFTER_SWEEP)],
    then: 'hiveTitanLie',
  }),
  hiveTitanDuskSweep: hiveTitan('Black Suns and Rake', {
    startup: STONES.spit,
    acts: [stones(5), sweep(SWEEP_AFTER_STONES)],
    then: 'hiveTitanLie',
  }),
  hiveTitanLastRing: hiveTitan('Last Ring of Light', {
    startup: RINGS.first,
    acts: [{ kind: 'rings', count: RING_COUNT, over: ringsOver(RING_COUNT) }],
    then: 'hiveTitanTired',
    bossUltimate: true,
    deaf: true,
    calloutUp: 92,
  }),
};
