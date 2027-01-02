import { defineMove } from '../../moves/define-move.js';
import {
  BOMBS,
  CRUSHER,
  DRILL,
  FLOOD,
  HARPOON,
  OPEN,
  PRESSURE,
  SPENT,
  STRUCK,
  TURN,
  VENT,
  WAIT,
  WAKE,
  WALK,
} from '../pressure-king-beats.js';

const ALWAYS = [[0, 999]];

// the Pressure King's moves strike nothing themselves: each is a few acts, begun `at` a tick of it and `over` after so
// many of their own (sim/bosses/pressure-king/play.js), and goes over into the move named in `then`. Its startup is
// how long its sign is seen before anything can hurt; `opens` is when his window stands open
function king(name, { startup, acts, ...extra }) {
  const length = Math.max(...acts.map(({ at = 0, over }) => at + over)) + 1;

  return defineMove({
    name,
    frames: [startup, length - startup, 0],
    damage: 0,
    hitbox: null,
    armor: true,
    quiet: true,
    calm: true,
    whose: 'king',
    acts,
    ...extra,
  });
}

const act = (kind, { over }, extra = {}) => ({ kind, over, ...extra });

const standsOpen = (name, acts) => king(name, { startup: 1, acts, opens: ALWAYS });

export const PRESSURE_KING_MOVES = {
  kingWake: king('The Pressure King', {
    startup: WAKE.over,
    acts: [act('wake', WAKE)],
    vanish: [0, WAKE.stands],
  }),
  kingWait: king('Breath', { startup: 1, acts: [act('wait', WAIT)] }),
  kingTurn: king('Turn', { startup: 1, acts: [act('turn', TURN)] }),
  kingWalk: king('Pace', { startup: 1, acts: [act('walk', WALK)] }),
  kingHarpoon: king('Harpoon', { startup: HARPOON.fires, acts: [act('harpoon', HARPOON)] }),
  kingTwoHarpoons: king('Harpoon', {
    startup: HARPOON.fires,
    acts: [act('harpoon', HARPOON), act('harpoon', HARPOON, { at: HARPOON.over, aims: true })],
  }),
  kingCrusher: king('Crusher', { startup: CRUSHER.lands, acts: [act('crusher', CRUSHER)] }),
  kingDrillRun: king('Drill Run', {
    startup: DRILL.goes,
    acts: [act('drill', DRILL)],
    then: 'kingStuck',
  }),
  kingStuck: standsOpen('Stuck Fast', [act('open', OPEN)]),
  kingBombs: king('Depth Bombs', { startup: BOMBS.throws, acts: [act('bombs', BOMBS)] }),
  kingStruck: standsOpen('Struck', [act('struck', STRUCK), act('open', OPEN, { at: STRUCK.over })]),
  kingPressure: king('Pressure', {
    startup: PRESSURE.first,
    acts: [act('pressure', PRESSURE, { steady: true })],
  }),
  kingVent: king('Blows Off', { startup: VENT.over, acts: [act('vent', VENT)] }),
  kingFlood: king('The Flood', {
    startup: FLOOD.stands,
    acts: [act('flood', FLOOD, { steady: true })],
    then: 'kingSpent',
    bossUltimate: true,
    calloutUp: 148,
  }),
  kingSpent: standsOpen('Spent', [act('open', SPENT, { beats: SPENT })]),
};
