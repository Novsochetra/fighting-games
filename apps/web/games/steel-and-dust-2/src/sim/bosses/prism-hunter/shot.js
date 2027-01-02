import { SHOT } from '../../../data/enemies/prism-hunter-beats.js';
import { SHOT_HIT } from '../../../data/enemies/prism-hunter-hits.js';
import { heroNear } from '../../coop/heroes.js';
import { showHint } from '../../hints.js';
import { dropMirrors, hangMirror } from '../../hazards/prism-hunter-mirror.js';
import { passes, shareOf } from './duel.js';
import { FADES, shineAlong } from './light.js';
import { atRest, faceHero, standOnFloor } from './place.js';
import { shotWay } from './shot-way.js';

const { opens, flies, fires, burns } = SHOT;
const DONE = fires + burns + FADES;
const JOINED = opens + flies;

function sendMirrors(game, boss, act) {
  act.way ??= shotWay(boss, heroNear(game, boss.x).x);
  const share = shareOf(act, opens, JOINED);
  boss.duel.sent = act.way.mirrors.map((spot) => ({ ...spot, share }));
  if (passes(act, opens)) {
    game.io.sfx('hunterMirrors', false, { x: boss.x });
  }
}

// the low ones hang where a blade reaches them
function joinMirrors(game, boss, act) {
  act.way.mirrors.forEach(({ x, y, isLow }, i) => {
    if (isLow) {
      hangMirror(game, { x, y, boss, place: i, legs: act.way.legs });
    }
  });

  game.io.sfx('hunterAims', false, { x: boss.x });
  showHint(game, 'hunterMirror');
}

export function playShot(game, boss, act) {
  const { duel } = boss;
  standOnFloor(game, boss);
  if (act.age < opens) {
    faceHero(game, boss);
    duel.pose = ['aim', 0];
    return;
  }

  duel.pose = act.age < DONE ? ['aim', 1] : atRest(duel);
  if (act.age >= DONE) {
    return;
  }

  sendMirrors(game, boss, act);
  if (passes(act, JOINED)) {
    joinMirrors(game, boss, act);
  }

  if (passes(act, fires)) {
    dropMirrors(game);
  }

  const { legs } = act.way;
  const beam = { legs, beats: SHOT, shows: JOINED, hit: SHOT_HIT, sound: 'hunterFires' };
  shineAlong(game, boss, act, beam);
}
