import { CAGE } from '../../../data/enemies/prism-hunter-beats.js';
import { CAGE_HIT } from '../../../data/enemies/prism-hunter-hits.js';
import { CAGE_AT } from '../../../data/enemies/prism-hunter-places.js';
import { allHeroesDown, heroesOf, inFight } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { rowOfBars } from './cage-rows.js';
import { crystalsAt } from './crystals.js';
import { passes, shareOf } from './duel.js';
import { faceHero, standOnFloor } from './place.js';
import { strikeArea } from './strikes.js';

const { rows, warn, stands, breaks, calls, eases } = CAGE;
const SHIFT = 3;

const isThere = ({ age }) => age < stands + breaks;

function callRow(game, boss, act, breaksOutAt) {
  const heroes = heroesOf(game).filter(inFight);
  const row = rowOfBars(boss.duel, { heroes, last: act.gaps });
  act.turn = (act.turn ?? 0) + SHIFT;
  act.gaps = row.gaps;
  const crystals = crystalsAt(row.bars, { from: boss.x, shift: act.turn });
  act.called = [...(act.called ?? []), { crystals, breaksOutAt, struck: new Set() }];
  game.io.sfx('hunterCageMarks', false, { x: boss.duel.middle });
}

function strikeRow(game, boss, { crystals, struck }) {
  for (const { x, tall, age } of crystals) {
    if (age >= 0 && age < stands) {
      const area = { x: x - CAGE_AT.half, y: boss.y - tall, width: CAGE_AT.half * 2, height: tall };
      strikeArea(game, { area, x, hit: CAGE_HIT, struck });
    }
  }
}

function playRow(game, boss, act, breaksOutAt) {
  if (passes(act, breaksOutAt - warn)) {
    callRow(game, boss, act, breaksOutAt);
  }

  if (passes(act, breaksOutAt)) {
    shake(game, 5, 20);
    game.io.sfx('hunterCage', false, { x: boss.duel.middle });
  }
}

// the last of one row still break while the floor cracks for the next
function standRows(game, boss, { called = [], age }) {
  const now = called.map(({ crystals, breaksOutAt, struck }) => ({
    struck,
    crystals: crystals
      .map((crystal) => ({ ...crystal, age: age - breaksOutAt - crystal.waits }))
      .filter(isThere),
  }));
  const crystals = now.flatMap((row) => row.crystals);
  if (crystals.length) {
    boss.duel.cage = { crystals, floor: boss.y };
  }

  now.forEach((row) => strikeRow(game, boss, row));
}

export function playCage(game, boss, act) {
  const { duel } = boss;
  if (allHeroesDown(game)) {
    act.age = act.over;
    return;
  }

  standOnFloor(game, boss);
  if (act.age < calls) {
    faceHero(game, boss);
  }

  duel.pose = ['call', 0];
  duel.blaze = Math.min(shareOf(act, 8, calls + 20), 1 - shareOf(act, act.over - eases, act.over));
  if (passes(act, 4)) {
    game.io.sfx('hunterDusk', false, { x: boss.x });
  }

  rows.forEach((beat) => playRow(game, boss, act, beat));
  standRows(game, boss, act);
}
