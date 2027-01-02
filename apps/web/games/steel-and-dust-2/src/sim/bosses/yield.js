import { FX_COLORS } from '../../art/fx-colors.js';
import { surfaceAt } from '../../data/missions/floods.js';
import { floodSplash, goldMotes } from '../fx/flood-fx.js';
import { addSparks } from '../fx/particles.js';
import { currentZone } from '../stage/mission.js';
import { updateHiveTitanEnd } from './hive-titan/end.js';
import { endOfAp } from './ap-end.js';
import { endOfWarden } from './gravity-warden/end.js';
import { endOfSiegeBrute } from './siege-brute/end.js';
import { endOfTyrant } from './signal-tyrant/end.js';
import { endOfHunter } from './prism-hunter/end.js';
import { FALSE_NAGA_END } from './false-naga-end.js';
import { endOfKrut } from './krut/calm.js';
import { endOfKing } from './pressure-king/end.js';
import { flashStone } from './stone-light.js';
import { BREAKS_AT, CLIMB_TICKS, STONE_LASTS, climbAt, isInGold } from './yield-frames.js';

const BOW_TICKS = 124;
// he stays bowed until the flood he goes down into stands over the road, but not for ever
const LONGEST_BOW = 210;
const COVERS = 2;
const PACE = 1.15;
// he goes deeper as he wades away toward his pedestal, till the flood is over his crown
const DEEPENS_WITHIN = 90;
const SINK_SPEED = 1.5;
const UNDER = 112;
// how far up him the gold rises
const TALL = 77;
// the ticks in which the gold that rises off him has come from all of him once
const GLOWS_OVER = 9;

function goTo(boss, phase) {
  Object.assign(boss.yielding, { phase, time: 0 });
}

export function startYielding(boss) {
  const { ends, from = 'bow' } = boss.def.yields;
  boss.yielding = { phase: from, time: 0, sunk: 0, ends };
}

const waterOverRoad = (game, { x, y }) =>
  !game.terrain.floods || surfaceAt(game.terrain, x) <= y - COVERS;

function bow(game, boss, { time }) {
  if (time < BOW_TICKS || (time < LONGEST_BOW && !waterOverRoad(game, boss))) {
    return;
  }

  const pedestal = currentZone(game)?.pedestal;
  if (pedestal) {
    boss.facing = Math.sign(pedestal.x - boss.x) || boss.facing;
  }

  goTo(boss, pedestal ? 'wade' : 'sink');
}

function goUnder(game, boss, phase) {
  floodSplash(game, boss, { vol: 0.7 });
  goTo(boss, phase);
}

function wade(game, boss, yielding) {
  const { pedestal } = currentZone(game);
  const gap = pedestal.x - boss.x;
  boss.x += Math.sign(gap) * Math.min(Math.abs(gap), PACE);
  if (Math.abs(gap) < DEEPENS_WITHIN) {
    yielding.sunk += SINK_SPEED;
  }

  if (yielding.sunk >= UNDER) {
    goUnder(game, boss, 'climb');
  }
}

function sink(game, boss, yielding) {
  yielding.sunk += SINK_SPEED;
  if (yielding.sunk >= UNDER) {
    boss.removed = true;
  }
}

function shineFrom(game, { x, row, foot }, { time }) {
  const { aside, under } = climbAt(time);
  const up = (TALL * (time % GLOWS_OVER)) / GLOWS_OVER;
  goldMotes(game, { x: x + aside, y: Math.min(foot, row + under - up) });

  if (time === BREAKS_AT) {
    floodSplash(game, { x: x + aside, y: foot }, { vol: 0.5 });
    addSparks(game, { x: x + aside, y: foot, count: 26, color: FX_COLORS.gazeGold, speed: 3 });
  }
}

function climb(game, boss, yielding) {
  const { pedestal } = currentZone(game);
  boss.dripping = 90;
  if (isInGold(yielding)) {
    shineFrom(game, pedestal, yielding);
  }

  const { time } = yielding;
  const { aside, steps } = climbAt(time);
  if (steps) {
    floodSplash(game, { x: pedestal.x + aside, y: pedestal.foot }, { vol: 0.5, scale: 1 });
  }

  if (time >= CLIMB_TICKS) {
    game.io.sfx('reform', false, { x: pedestal.x });
    goTo(boss, 'stone');
  }
}

function turnToStone(game, boss, { time }) {
  const { x, row } = currentZone(game).pedestal;
  goldMotes(game, { x, y: row - TALL * Math.min(1, time / STONE_LASTS) });
  if (time < STONE_LASTS) {
    return;
  }

  flashStone(game, { x, y: row - TALL / 2 });
  goTo(boss, 'rest');
}

const PHASES = { bow, wade, sink, climb, stone: turnToStone, rest: () => {}, ...FALSE_NAGA_END };

// an end of another kind than his, by the name the type gives it (`ends`), and its first phase (`from`)
const OWN_ENDS = {
  ap: endOfAp,
  krut: endOfKrut,
  warden: endOfWarden,
  tyrant: endOfTyrant,
  king: endOfKing,
  siegeBrute: endOfSiegeBrute,
  prismHunter: endOfHunter,
};

// beaten, he is not killed: he bows to the hero, wades to the pedestal he came down from, climbs it
// and is stone again; a road with no pedestal of his takes him back under the flood
export function updateYielding(game, boss) {
  if (boss.def.apart) {
    updateHiveTitanEnd(game, boss);

    return;
  }

  const { yielding } = boss;
  const ownEnd = OWN_ENDS[boss.def.yields.ends];
  if (ownEnd) {
    ownEnd(game, boss);
    return;
  }

  yielding.time++;
  PHASES[yielding.phase](game, boss, yielding);
}

const GOING_UNDER = new Set(['bow', 'wade', 'sink']);

export const goesUnder = (game) => GOING_UNDER.has(game.boss?.yielding?.phase);

// the loot time waits until he is stone, and has been looked at (`still`), so the road never closes on
// him half way
export function isYielding(game) {
  const { yielding, def } = game.boss ?? {};
  if (!yielding) {
    return false;
  }

  return yielding.phase !== 'rest' || yielding.time < (def?.yields?.still ?? 0);
}
