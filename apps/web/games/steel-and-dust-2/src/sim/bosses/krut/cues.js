import { bodyPoint, bodySize } from '../../fighters/body-point.js';
import { throwFeathers } from '../../hazards/krut-feathers.js';
import { rainFeathers } from '../../hazards/krut-rain.js';
import { calmGale, raiseGale } from '../../stage/gale.js';
import { addBurst } from '../../summons/bursts.js';
import { comeInTongue, landOnStone, lightEyes, tearTongue } from './arrive.js';
import { flyLeg, legAt } from './flight.js';
import { bringDust, hideInStorm, kindleEyes } from './storm.js';
import {
  drop,
  gatherOverHero,
  isDropping,
  isWaitingAbove,
  landHard,
  landSoftly,
  waitAbove,
} from './stoop.js';
import { flyPass, isPassing, sendShadow } from './swoop.js';

// the edge of the wing drawn back, in his own units (body-point.js), and the size of the light on it
const WING = { ahead: -26, up: 54 };

function lightWing(game, boss) {
  addBurst(game, { sprite: 'glint', ...bodyPoint(boss, WING), scale: bodySize(boss, 1.4) });
}

const beatWings = (game, boss) => game.io.sfx('wingBeat', false, { x: boss.x });

const rankAt = (move, time) => move.rain?.indexOf(time) ?? -1;

// Krut's beats, read with the other bosses' in move-cues.js: [is it this tick, what happens]. His
// flight comes first, as the rest reads where he is
export const KRUT_CUES = [
  [(move, time) => Boolean(move.hidesInTongue) && time === 0, comeInTongue],
  [(move, time) => Boolean(move.tears) && time === 0, tearTongue],
  [(move, time) => time === move.hides, hideInStorm],
  [(move, time) => Boolean(legAt(move, time)), flyLeg],
  [isPassing, flyPass],
  [(move, time) => time === move.pass?.shadowAt, sendShadow],
  [(move, time) => time === move.stoop?.marksAt, gatherOverHero],
  [isWaitingAbove, waitAbove],
  [isDropping, drop],
  [(move, time) => time === move.landsHardAt, landHard],
  [(move, time) => time === move.landsSoftlyAt, landSoftly],
  [(move, time) => time === move.wingLightAt, lightWing],
  [(move, time) => Boolean(move.wingBeats?.includes(time)), beatWings],
  [(move, time) => time === move.feathersAt, throwFeathers],
  [
    (move, time) => rankAt(move, time) >= 0,
    (game, boss, move, time) => rainFeathers(game, boss, rankAt(move, time)),
  ],
  [(move, time) => Boolean(move.gale) && time === 0, raiseGale],
  [(move, time) => Boolean(move.dust) && time === 0, bringDust],
  [(move, time) => time === move.eyes?.at, kindleEyes],
  [(move, time) => time === move.lightsAt, lightEyes],
  [(move, time) => Boolean(move.lands) && time === 0, landOnStone],
  // struck down, he lets his gale go
  [(move, time) => Boolean(move.stills) && time === 0, calmGale],
];
