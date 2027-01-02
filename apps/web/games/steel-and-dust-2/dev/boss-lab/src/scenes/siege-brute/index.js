import {
  BOMBS,
  CHARGE,
  CRUSH,
  HAMMER,
  RISE,
  WRATH,
} from '../../../../../src/data/enemies/siege-brute-beats.js';
import { chargeBlow } from '../../../../../src/sim/bosses/siege-brute/charge.js';
import { crushBlow } from '../../../../../src/sim/bosses/siege-brute/crush.js';
import { hammerBlow } from '../../../../../src/sim/bosses/siege-brute/hammer.js';
import { BOMB_SCENES } from './bombs.js';
import { CHARGE_SCENES } from './charge.js';
import { CRUSH_SCENES } from './crush.js';
import { END_SCENES } from './ends.js';
import { GUN_SCENES } from './gun.js';
import { HAMMER_SCENES } from './hammer.js';
import { BODY_PICTURES, EFFECT_PICTURES } from './pictures.js';
import { TIRED_SCENES } from './tired.js';

const BEATS = {
  ...{ hammer: HAMMER, charge: CHARGE, bombs: BOMBS, crush: CRUSH, wrath: WRATH, rise: RISE },
};
const BLOWS = {
  hammer: (_, act) => hammerBlow(act),
  crush: (_, act) => crushBlow(act),
  charge: chargeBlow,
};

// an act has gone on by a tick once the game is drawn: its blow is that of the tick just played
function blowsOf(boss) {
  return (boss.duel?.acts ?? [])
    .filter(({ kind, last, over }) => BLOWS[kind] && last >= 0 && last < over)
    .map((act) => BLOWS[act.kind](boss, { ...act, age: act.last }))
    .filter(Boolean);
}

export const SIEGE_BRUTE_LAB = {
  name: 'Siege Brute',
  boss: { theme: 'taProhm', kind: 'siegeBrute', rises: 'siegeRise' },
  beatsOf: ({ kind, beats }) => BEATS[kind] ?? beats ?? {},
  blowsOf,
  groups: [
    ...[HAMMER_SCENES, GUN_SCENES, CHARGE_SCENES, BOMB_SCENES, CRUSH_SCENES, TIRED_SCENES],
    ...[END_SCENES, EFFECT_PICTURES, BODY_PICTURES],
  ],
};
