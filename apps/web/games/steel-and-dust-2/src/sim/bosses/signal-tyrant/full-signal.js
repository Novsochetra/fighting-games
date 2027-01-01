import { FULL, VOLLEY_AT } from '../../../data/enemies/signal-tyrant-beats.js';
import { allHeroesDown, heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { callColumn } from '../../hazards/signal-tyrant-column.js';
import { fillDig } from '../../hazards/signal-tyrant-flood.js';
import { passes, shareOf } from './duel.js';
import { chips } from './dust.js';
import { faceHero, rowAt, standOnFloor } from './place.js';

const EDGE = 12;
// the gap is at most so many columns from the hero, and never where the last one was
const REACHED = 2;

const rowOfSpots = ({ left, right }) => {
  const count = Math.floor((right - left - EDGE * 2) / VOLLEY_AT.apart) + 1;
  const first = (left + right - (count - 1) * VOLLEY_AT.apart) / 2;

  return Array.from({ length: count }, (_, i) => first + i * VOLLEY_AT.apart);
};

const nearestTo = (spots, x) =>
  spots.reduce((best, spot, i) => (Math.abs(spot - x) < Math.abs(spots[best] - x) ? i : best), 0);

export function volleySpots(duel, { x, last = null, pick = Math.random }) {
  const spots = rowOfSpots(duel);
  const near = nearestTo(spots, x);
  const open = spots
    .map((_, i) => i)
    .filter((i) => i !== last && Math.abs(i - near) <= REACHED && Math.abs(i - near) > 0);
  const gap = open[Math.floor(pick() * open.length)];

  return { gap, spots: spots.filter((_, i) => i !== gap) };
}

function callRow(game, boss, act) {
  const { duel } = boss;
  const { x } = heroNear(game, boss.x);
  const { gap, spots } = volleySpots(duel, { x, last: act.gap });
  act.gap = gap;
  const { warn, burns } = FULL;
  for (const spot of spots) {
    const at = { x: spot, floor: rowAt(game, spot), half: VOLLEY_AT.half };
    callColumn(game, { ...at, warn, burns, inRow: true });
  }

  fillDig(game, { dig: duel.places.dig, warn, burns });
  game.io.sfx('tyrantMarks', false, { x: duel.middle });
}

function driveIn(game, boss) {
  const x = boss.x + boss.facing * 40;
  chips(game, { x, y: boss.y, count: 16, spread: 16, up: 3 });
  shake(game, 6, 28);
  game.io.sfx('tyrantFull', false, { x: boss.x });
}

export function playFull(game, boss, act) {
  const { duel } = boss;
  if (allHeroesDown(game)) {
    act.age = act.over;
    return;
  }

  standOnFloor(game, boss);
  if (act.age < FULL.drives) {
    faceHero(game, boss);
  }

  duel.pose = act.age < FULL.drives ? ['rake', 1] : ['signal', 2];
  const comes = shareOf(act, FULL.drives, FULL.drives + FULL.eases);
  duel.roar = Math.min(comes, 1 - shareOf(act, FULL.over - FULL.eases, FULL.over));
  if (passes(act, FULL.drives)) {
    driveIn(game, boss);
  }

  for (const beat of FULL.volleys) {
    if (passes(act, beat - FULL.warn)) {
      callRow(game, boss, act);
    }

    if (passes(act, beat)) {
      shake(game, 6, 16);
      game.io.sfx('tyrantVolley', false, { x: duel.middle });
    }
  }
}
