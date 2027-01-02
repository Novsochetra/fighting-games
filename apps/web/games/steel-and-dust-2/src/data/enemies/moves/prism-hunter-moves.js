import { defineMove } from '../../moves/define-move.js';
import {
  CAGE,
  DARTS,
  HIGH_BEAM,
  HOP,
  KNEEL,
  LEAP,
  LONG_KNEEL,
  LOW_BEAM,
  RISE,
  SHOT,
  SLEEP,
  STAND,
  STRUCK,
  THRUST,
  WRATH,
} from '../prism-hunter-beats.js';

const ALWAYS = [[0, 999]];

// the Prism Hunter's moves strike nothing themselves: each is a few acts, begun `at` a tick of it and `over` after so
// many of their own (sim/bosses/prism-hunter/play.js), and goes over into the move named in `then`. Its startup is how
// long it is before anything can hurt; `opens` is when his core lies bare
function hunter(name, { startup, acts, ...extra }) {
  const length = Math.max(...acts.map(({ at = 0, over }) => at + over)) + 1;

  return defineMove({
    name,
    frames: [startup, length - startup, 0],
    damage: 0,
    hitbox: null,
    armor: true,
    quiet: true,
    calm: true,
    whose: 'prismHunter',
    acts,
    ...extra,
  });
}

const act = (kind, { over }, extra = {}) => ({ kind, over, ...extra });
const open = (name, kind, beats) =>
  hunter(name, { startup: 1, acts: [act(kind, beats)], opens: ALWAYS });

// before he sends his light across the whole floor he takes his place at the side away from the hero
const fromHisPlace = (kind, beats) => [act('hop', HOP), act(kind, beats, { at: HOP.over })];
const lowBeam = fromHisPlace('lowBeam', LOW_BEAM);
const beamFires = HOP.over + LOW_BEAM.fires;

export const PRISM_HUNTER_MOVES = {
  hunterSleeps: hunter('Asleep', {
    startup: SLEEP.over,
    acts: [act('sleep', SLEEP)],
    vanish: [0, 999],
    // he sleeps on his own ground before the screen has come to it
    roams: true,
  }),
  hunterRises: hunter('Prism Hunter', {
    startup: RISE.over,
    acts: [act('rise', RISE)],
    vanish: [0, RISE.stands],
  }),
  hunterStands: hunter('Stand', { startup: 1, acts: [act('stand', STAND)] }),
  hunterThrust: hunter('Lance Thrust', { startup: THRUST.lands, acts: [act('thrust', THRUST)] }),
  hunterLowBeam: hunter('Low Beam', { startup: beamFires, acts: lowBeam }),
  hunterShot: hunter('Mirror Shot', {
    startup: HOP.over + SHOT.fires,
    acts: fromHisPlace('shot', SHOT),
  }),
  hunterLeap: hunter("Hunter's Leap", { startup: LEAP.lands, acts: [act('leap', LEAP)] }),
  hunterDarts: hunter('Star Darts', { startup: DARTS.first, acts: [act('darts', DARTS)] }),
  hunterKneels: open('Cools Down', 'kneel', KNEEL),
  hunterKneelsLong: open('Burned Out', 'longKneel', LONG_KNEEL),
  hunterStruck: open('Struck by His Own Light', 'struck', STRUCK),
  hunterWrath: hunter('A Mirror Cracks', { startup: WRATH.over, acts: [act('wrath', WRATH)] }),
  hunterTwoBeams: hunter('Low Beam', {
    startup: beamFires,
    acts: [...lowBeam, act('highBeam', HIGH_BEAM, { at: HOP.over + HIGH_BEAM.at })],
  }),
  hunterCage: hunter('Prism Cage', {
    startup: CAGE.rows[0],
    acts: [act('cage', CAGE)],
    then: 'hunterKneelsLong',
    bossUltimate: true,
    calloutUp: 148,
  }),
};
