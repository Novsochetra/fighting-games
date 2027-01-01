import { defineMove } from '../../moves/define-move.js';
import {
  COIL,
  FULL,
  HIGH_COIL,
  LEAP,
  RAKE,
  REST,
  RISE,
  SKY,
  SLIP,
  STAND,
  STRUCK,
  THREAD,
  WRATH,
} from '../signal-tyrant-beats.js';

const ALWAYS = [[0, 999]];

// the Signal Tyrant's moves strike nothing themselves: each is a few acts, begun `at` a tick of it and `over`
// after so many of their own (sim/bosses/signal-tyrant/play.js), may wait `spare` ticks more, and goes over into the move named in `then`.
// Its startup is how long its sign is seen before anything can hurt; `opens` is when his core lies bare
function tyrant(name, { startup, acts, spare = 0, ...extra }) {
  const length = Math.max(...acts.map(({ at = 0, over }) => at + over)) + 1 + spare;

  return defineMove({
    name,
    frames: [startup, length - startup, 0],
    damage: 0,
    hitbox: null,
    armor: true,
    quiet: true,
    calm: true,
    whose: 'tyrant',
    acts,
    ...extra,
  });
}

const act = (kind, { over }, extra = {}) => ({ kind, over, ...extra });
const lowShot = act('shot', COIL, { lane: 'low' });
const open = (name, kind, beats) =>
  tyrant(name, { startup: 1, acts: [act(kind, beats)], opens: ALWAYS });

export const SIGNAL_TYRANT_MOVES = {
  tyrantRise: tyrant('Signal Tyrant', {
    startup: RISE.over,
    acts: [act('rise', RISE)],
    vanish: [0, RISE.stands],
  }),
  tyrantStand: tyrant('Stand', { startup: 1, acts: [act('stand', STAND)] }),
  tyrantRake: tyrant('Claw Rake', { startup: RAKE.lands, acts: [act('rake', RAKE)] }),
  tyrantShot: tyrant('Coil Shot', { startup: COIL.fires, acts: [lowShot] }),
  tyrantLeap: tyrant('Star Leap', { startup: LEAP.lands, acts: [act('leap', LEAP)] }),
  tyrantSky: tyrant('Sky Signal', { startup: SKY.first + SKY.warn, acts: [act('sky', SKY)] }),
  tyrantThread: tyrant("The Keeper's Thread", {
    startup: THREAD.rings[0],
    acts: [act('thread', THREAD)],
    spare: 80,
  }),
  tyrantOverheated: open('Overheated', 'rest', REST),
  tyrantStruck: open('Struck Down', 'struck', STRUCK),
  tyrantSlips: open('Loses His Feet', 'slip', SLIP),
  tyrantWrath: tyrant('Roar of Light', { startup: WRATH.over, acts: [act('wrath', WRATH)] }),
  tyrantTwoShots: tyrant('Coil Shot', {
    startup: COIL.fires,
    acts: [lowShot, act('shot', HIGH_COIL, { at: HIGH_COIL.at, lane: 'high' })],
  }),
  tyrantFullSignal: tyrant('Full Signal', {
    startup: FULL.volleys[0],
    acts: [act('full', FULL)],
    then: 'tyrantOverheated',
    bossUltimate: true,
    calloutUp: 106,
  }),
};
