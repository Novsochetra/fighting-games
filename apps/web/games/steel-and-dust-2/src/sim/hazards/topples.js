import { KEPT, SHORE, TOPPLE, TRUNK, giveOf, stuffOf, toppleSpan } from '../../data/topples.js';
import { overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { puffShore, shedGrit, spitBricks } from '../fx/topple-fx.js';
import { startleTells } from './covers.js';
import { landTopple } from './topple-crush.js';

const NEXT = { giving: ['falling', giveOf], falling: ['down', () => TOPPLE.fall] };

export function createTopples(topples = []) {
  return topples.map((topple) => ({
    ...topple,
    state: 'standing',
    time: 0,
    guard: 0,
    met: 0,
    landedAt: null,
    shores: topple.shores.map((shore) => ({ ...shore, standing: true, time: 0 })),
  }));
}

export const deckOf = ({ x, y, length, deck, direction }) => ({
  x: direction < 0 ? x - length : x,
  y,
  width: length,
  kind: deck,
  // never dropped through, and raiders under it leap up to a hero on it
  afloat: true,
  roof: true,
});

// the bridges already down, which a run's terrain keeps when it is laid out again
export const toppleDecks = (topples = []) =>
  topples.filter((topple) => topple.deck && topple.state === 'down').map(deckOf);

export function shoreBox({ x, y, trunk }) {
  const { halfWidth, height } = trunk ? TRUNK : SHORE;

  return { x: x - halfWidth, y: y - height, width: halfWidth * 2, height };
}

export const standingShores = (topple) => topple.shores.filter((shore) => shore.standing);

export function knockShore(game, topple, shore) {
  Object.assign(shore, { standing: false, time: 0 });
  const leaning = standingShores(topple).length > 0;
  Object.assign(topple, { state: leaning ? 'leaning' : 'giving', time: 0, guard: TOPPLE.guard });

  if (!leaning) {
    startleTells(game, toppleSpan(topple));
  }

  puffShore(game, shore);
  shake(game, leaning ? 2 : 3, leaning ? 10 : giveOf(topple));
  game.io.sfx(shore.trunk ? 'branchSnap' : 'timber', false, { x: shore.x, vol: 0.7 });
  game.io.sfx(leaning ? 'creak' : stuffOf(topple).groan, false, { x: topple.x });
}

// a boss's roar, or anything that must bring it down at once, knocks out all that holds it up
export function knockAllShores(game, topple) {
  const [last, ...rest] = standingShores(topple).reverse();
  if (!last) {
    return;
  }

  for (const shore of rest) {
    Object.assign(shore, { standing: false, time: 0 });
    puffShore(game, shore);
  }

  knockShore(game, topple, last);
}

const isKept = ({ forBoss, met }, boss) => forBoss && (!boss || met < KEPT.ticks);

function shakeShore(game, topple, shore) {
  topple.guard = KEPT.every;
  puffShore(game, shore);
  game.io.sfx('blunt', false, { x: shore.x, vol: 0.5 });
}

export function strikeShoresIn(game, area) {
  for (const topple of (game.topples ?? []).filter(({ guard }) => guard === 0)) {
    const struck = standingShores(topple).find((shore) => overlaps(area, shoreBox(shore)));

    if (struck && isKept(topple, game.boss)) {
      shakeShore(game, topple, struck);
    } else if (struck) {
      knockShore(game, topple, struck);
    }
  }
}

function advance(game, topple) {
  const next = NEXT[topple.state];
  if (!next || topple.time < next[1](topple)) {
    return;
  }

  Object.assign(topple, { state: next[0], time: 0 });
  if (topple.state === 'down') {
    landTopple(game, topple, deckOf(topple));
  }
}

const SHEDDING = { leaning: shedGrit, giving: spitBricks, falling: spitBricks };

export function updateTopples(game) {
  for (const topple of game.topples ?? []) {
    topple.time++;
    topple.guard = Math.max(0, topple.guard - 1);
    topple.met += game.boss ? 1 : 0;
    topple.shores.forEach((shore) => shore.time++);

    SHEDDING[topple.state]?.(game, topple);
    advance(game, topple);
  }
}
