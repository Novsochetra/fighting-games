import { PB_FALL } from './backdrops/phnom-banan-fall.js';
import { PB_HOIST } from './backdrops/phnom-banan-hoist.js';
import { DEEP_EXIT, SHRINE_EXIT } from './missions/specs/26-phnom-banan-exits.js';

const planksGo = SHRINE_EXIT.brace;
const [batsStartUp] = PB_FALL.show.bats;

const FALL = [
  { at: 2, sound: 'plankGroan' },
  { at: 30, sound: 'plankGroan' },
  { at: planksGo, sound: 'plankSplit' },
  { at: planksGo + 4, sound: 'fallWind' },
  { at: planksGo + batsStartUp, sound: 'fallWings' },
  { at: SHRINE_EXIT.ride, sound: 'rubbleLanding' },
];

// the times of the hoist's picture count from its first bat
const { lasts, dark, great, outpour, weight } = PB_HOIST.show;
const firstBat = DEEP_EXIT.ride - lasts;
const RUSHES = [0, dark.ticks[1], dark.ticks[1] + 90, outpour.at];
// a great bat starts under the screen, and is level with the heroes this long after
const GREAT_IN_SIGHT = 20;
const EVENING = 180;

const HOIST = [
  { at: DEEP_EXIT.brace, sound: 'hoistStart' },
  // by the way gone and not by the clock, so the chain slows as the deck does and stops with it
  { every: 1 / 24, sound: 'hoistChain' },
  { every: 1 / 7, sound: 'hoistCreak' },
  { share: weight.at - 0.04, sound: 'weightPass' },
  ...RUSHES.map((after) => ({ at: firstBat + after, sound: 'darkWings' })),
  ...great.map(({ at }) => ({ at: firstBat + at + GREAT_IN_SIGHT, sound: 'greatWing' })),
  { at: DEEP_EXIT.ride - EVENING, sound: 'eveningCalm' },
  { at: DEEP_EXIT.ride, sound: 'hoistStop' },
];

// what each of this road's two rides sounds like, by its art: `at` a tick of the ride, `share` the
// tick it comes that far along its way, `every` each time it has gone that much further
export const RIDE_CUES = { [SHRINE_EXIT.art]: FALL, [DEEP_EXIT.art]: HOIST };
