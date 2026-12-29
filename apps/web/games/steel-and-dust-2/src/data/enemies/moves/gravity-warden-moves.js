import { defineMove } from '../../moves/define-move.js';
import {
  HAMMER,
  HOVER,
  PULL,
  REST,
  RISE,
  STRUCK,
  SUN,
  SWEEP,
  TWIN,
  WRATH,
  ZERO,
} from '../gravity-warden-beats.js';

const ALWAYS = [[0, 999]];

// the Gravity Warden's moves strike nothing themselves: each is a few acts, begun `at` a tick of it and `over`
// after so many of their own (sim/bosses/gravity-warden/play.js), and goes over into the move named in `then`.
// Its startup is how long its sign is seen before anything can hurt; `opens` is when his chest lies bare
function warden(name, { startup, acts, ...extra }) {
  const length = Math.max(...acts.map(({ at = 0, over }) => at + over)) + 1;

  return defineMove({
    name,
    frames: [startup, length - startup, 0],
    damage: 0,
    hitbox: null,
    armor: true,
    quiet: true,
    calm: true,
    whose: 'warden',
    acts,
    ...extra,
  });
}

const act = (kind, { over }, extra = {}) => ({ kind, over, ...extra });
const hammer = (at = 0) => act('hammer', HAMMER, { at });

export const GRAVITY_WARDEN_MOVES = {
  wardenRise: warden('Gravity Warden', {
    startup: RISE.over,
    acts: [act('rise', RISE)],
    vanish: [0, RISE.wakes],
  }),
  wardenHover: warden('Hover', { startup: 1, acts: [act('hover', HOVER)] }),
  wardenHammer: warden('Hammer Fall', { startup: HAMMER.lands, acts: [hammer()] }),
  wardenTwin: warden('Twin Fall', { startup: TWIN.lands, acts: [act('twin', TWIN)] }),
  wardenSweep: warden('Long Sweep', { startup: SWEEP.goes, acts: [act('sweep', SWEEP)] }),
  wardenSun: warden('Falling Sun', { startup: SUN.thrown, acts: [act('sun', SUN)] }),
  wardenPull: warden('Pull', {
    startup: PULL.bursts,
    acts: [act('pull', PULL)],
    opens: [[PULL.opens, PULL.over]],
  }),
  wardenBurntOut: warden('Burnt Out', { startup: 1, acts: [act('rest', REST)], opens: ALWAYS }),
  wardenStruck: warden('Struck Down', {
    startup: 1,
    acts: [act('struck', STRUCK)],
    opens: ALWAYS,
  }),
  wardenWrath: warden('Roar of Light', { startup: WRATH.over, acts: [act('wrath', WRATH)] }),
  wardenTwoHammers: warden('Hammer Fall', {
    startup: HAMMER.lands,
    acts: [hammer(), hammer(HAMMER.again)],
  }),
  wardenSunSplits: warden('Falling Sun', {
    startup: SUN.thrown,
    acts: [act('sun', SUN, { splits: true })],
  }),
  wardenZeroWeight: warden('Zero Weight', {
    startup: ZERO.spins,
    acts: [act('zero', ZERO)],
    then: 'wardenBurntOut',
    bossUltimate: true,
    calloutUp: 100,
  }),
};
