import { LEAP } from '../../../data/enemies/prism-hunter-beats.js';
import { LEAP_HIT } from '../../../data/enemies/prism-hunter-hits.js';
import { LANCE, LEAP_AT } from '../../../data/enemies/prism-hunter-places.js';
import { clamp, lerp } from '../../../lib/math.js';
import { groundAt } from '../../stage/terrain.js';
import { releaseDust } from '../../hazards/prism-hunter-dust.js';
import { pound } from './chips.js';
import { passes, shareOf } from './duel.js';
import { atRest, faceHero, footingOf, keepInside, preyOf, standOnFloor } from './place.js';
import { strikeArea } from './strikes.js';

// so far over the floor all of him is out of the picture
const SKY = 200;
const FOLLOWS = 4.2;
const STRIKES_FOR = 4;
const WAVES_APART = 30;
// half of the way from his hips to the point of his lance: both come down within the mark
const MIDDLE = LANCE.leaping.ahead / 2;

const markOf = ({ x, row, floor }, share) => ({
  ...{ from: x - LEAP_AT.half, to: x + LEAP_AT.half },
  ...{ floor: Math.min(row, floor), share },
});

function follow(game, boss, act) {
  const prey = preyOf(game, boss);
  act.x ??= boss.x;
  act.x += clamp(keepInside(boss.duel, prey.x) - act.x, -FOLLOWS, FOLLOWS);
  act.floor = groundAt(game.terrain, act.x);
  act.row = footingOf(game, prey);
}

function goUp(game, boss, act) {
  if (passes(act, LEAP.jumps)) {
    act.from = boss.x;
    pound(game, { x: boss.x, floor: boss.y }, { half: 30, force: 3 });
    game.io.sfx('hunterLeaps', false, { x: boss.x });
  }

  const share = shareOf(act, LEAP.jumps, LEAP.gone);
  boss.duel.above = SKY * share ** 1.3;
  boss.x = lerp(act.from ?? boss.x, act.x, share * 0.4);
}

function comeDown(game, boss, act) {
  if (passes(act, LEAP.gone)) {
    boss.facing = Math.sign(act.x - boss.x) || boss.facing;
  }

  const left = 1 - shareOf(act, LEAP.falls, LEAP.lands);
  boss.duel.above = SKY * left;
  boss.x = keepInside(boss.duel, act.x - boss.facing * (MIDDLE + left * 60));
  boss.y = act.floor;
  if (passes(act, LEAP.falls)) {
    game.io.sfx('hunterFalls', false, { x: act.x });
  }
}

function strike(game, boss, act) {
  const { x, floor } = act;
  const { half, tall } = LEAP_AT;
  const area = { x: x - half, y: floor - tall, width: half * 2, height: tall };
  strikeArea(game, { area, x, direction: boss.facing, hit: LEAP_HIT, struck: act.struck });
  if (passes(act, LEAP.lands)) {
    pound(game, act, { half, force: 6 });
    game.io.sfx('hunterLands', false, { x });
    releaseDust(game, { x: x - WAVES_APART, y: floor, direction: -1 });
    releaseDust(game, { x: x + WAVES_APART, y: floor, direction: 1 });
  }
}

function poseOf(duel, { age }) {
  if (age < LEAP.jumps) {
    return ['leap', 0];
  }

  return age < LEAP.rises ? ['leap', 1] : atRest(duel);
}

// out of the picture nothing reaches him
const hideFrom = (boss) => {
  boss.parts = boss.duel.above > LEAP_AT.tall ? [] : null;
};

export function playLeap(game, boss, act) {
  const { duel } = boss;
  act.struck ??= new Set();
  duel.pose = poseOf(duel, act);
  if (act.age < LEAP.jumps) {
    faceHero(game, boss);
    standOnFloor(game, boss);
  }

  if (act.age < LEAP.lock) {
    follow(game, boss, act);
  }

  if (act.age < LEAP.lands) {
    duel.marks.push(markOf(act, shareOf(act, 0, LEAP.lands)));
  }

  if (act.age < LEAP.gone) {
    goUp(game, boss, act);
  } else if (act.age <= LEAP.lands + 1) {
    comeDown(game, boss, act);
  } else {
    duel.above = 0;
    standOnFloor(game, boss);
  }

  hideFrom(boss);
  if (act.age >= LEAP.lands && act.age < LEAP.lands + STRIKES_FOR) {
    strike(game, boss, act);
  }
}
