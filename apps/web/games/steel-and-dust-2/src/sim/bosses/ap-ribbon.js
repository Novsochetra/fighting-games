import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { groundAt } from '../stage/terrain.js';
import { chinOf } from './ap-chin.js';
import { isMidSwoop } from './ap-drift.js';

const LINKS = 12;
// how long a link may be, and never so short that they pile up. Out of a swoop each draws in by so little a tick, as
// its end goes twelve times that
const LINK = { least: 3.4, hanging: 4, streaming: 6, drawsIn: 0.14, drawsOut: 0.25 };
// once she has climbed out of a swoop it falls fast, to hang under her again by the time her hair does
const HANGS = { hanging: 1.1, streaming: 0.25, falling: 2.4, heldBack: 2.2 };
const SWAY = { wide: 0.4, rate: 0.07, lag: 0.6 };

// while she backs away to lash and throws her hair it is drawn down and behind her, and no link of it comes
// further ahead of her chin than this
const HELD_BACK = { pull: 0.4, ahead: 6 };
// each of the first links keeps so far under her chin, whatever she does, and the rest as far as the last of
// them: over her mouth it would gag her. As she falls the row they keep to lies along her way
const UNDER = [2, 5, 8, 11];
// and as she levels out it swings down from there, so much of a slope a tick
const LEVELS = 0.14;
// let go, she is off faster than it can fall in behind her, so at first it is laid there, its end the last to come
const LAID = { ticks: 8, share: 0.36, later: 0.02 };
// it bends no more than this from one link to the next, or it would have an elbow
const BENDS = (34 / 180) * Math.PI;

const underAt = (i) => UNDER[Math.min(i, UNDER.length - 1)];

function wayOf(boss) {
  if (isMidSwoop(boss)) {
    return boss.moveTime < activeEnd(boss.move) ? 'streaming' : 'falling';
  }

  return boss.move?.beats === 'lash' ? 'heldBack' : 'hanging';
}

function reachOf(boss, way) {
  const reach = boss.ribbonReach ?? LINK.hanging;
  boss.ribbonReach =
    way === 'streaming'
      ? Math.min(LINK.streaming, reach + LINK.drawsOut)
      : Math.max(LINK.hanging, reach - LINK.drawsIn);

  return boss.ribbonReach;
}

function slopeOf(boss, way) {
  const falls = way === 'streaming' ? Math.max(0, boss.ai.swoop?.falls ?? 0) : 0;
  boss.ribbonSlope = Math.max(falls, (boss.ribbonSlope ?? 0) - LEVELS, 0);

  return boss.ribbonSlope;
}

// she sinks as fast as it falls, and it would pile up under her chin
const sinksBy = ({ vy = 0 }, way) => HANGS[way] + (way === 'streaming' ? 0 : Math.max(0, vy));

function holdBack(link, { facing }, chin) {
  link.x -= facing * HELD_BACK.pull;
  const over = (link.x - chin.x) * facing - HELD_BACK.ahead;
  if (over > 0) {
    link.x -= facing * over;
  }
}

// onto the line she came down
function layBehind(link, i, { chin, facing, falls }) {
  const back = ((i + 1) * LINK.streaming) / Math.hypot(1, falls);
  const share = LAID.share - i * LAID.later;
  link.x += (chin.x - facing * back - link.x) * share;
  link.y += (chin.y + underAt(i) - back * falls - link.y) * share;
}

// no longer than its reach from the link before it, and under her chin
function hangFrom(link, ahead, { row, reach }) {
  const dx = link.x - ahead.x;
  const dy = link.y - ahead.y;
  const long = Math.hypot(dx, dy) || 1;
  const share = clamp(long, LINK.least, reach) / long;
  link.y = Math.max(ahead.y + dy * share, row);

  const aside = Math.sqrt(Math.max(0, reach * reach - (link.y - ahead.y) ** 2));
  link.x = ahead.x + clamp(dx * share, -aside, aside);
}

const angleOf = (from, to) => Math.atan2(to.y - from.y, to.x - from.x);

export function bendAt(before, middle, after) {
  const turn = angleOf(middle, after) - angleOf(before, middle);

  return Math.atan2(Math.sin(turn), Math.cos(turn));
}

function unbend(link, ahead, before) {
  const bend = bendAt(before, ahead, link);
  const over = bend - clamp(bend, -BENDS, BENDS);
  if (over === 0) {
    return;
  }

  const way = angleOf(ahead, link) - over;
  const long = Math.hypot(link.x - ahead.x, link.y - ahead.y);
  link.x = ahead.x + Math.cos(way) * long;
  link.y = ahead.y + Math.sin(way) * long;
}

// the ribbon of light under her chin follows where she was, link after link: it hangs and sways as
// she drifts and streams out thin and long behind a swoop
export function trailRibbon(game, boss) {
  const chin = chinOf(boss);
  boss.ribbon ??= Array.from({ length: LINKS }, (_, i) => ({
    x: chin.x,
    y: chin.y + (i + 1) * LINK.hanging,
  }));

  const { facing } = boss;
  const way = wayOf(boss);
  const reach = reachOf(boss, way);
  const falls = slopeOf(boss, way);
  const isLaid = way === 'streaming' && boss.moveTime < boss.move.startup + LAID.ticks;
  let [before, ahead] = [null, chin];
  boss.ribbon.forEach((link, i) => {
    link.x += Math.sin(boss.animTime * SWAY.rate - i * SWAY.lag) * SWAY.wide;
    link.y += sinksBy(boss, way);
    if (way === 'heldBack') {
      holdBack(link, boss, chin);
    } else if (isLaid) {
      layBehind(link, i, { chin, facing, falls });
    }

    const behind = Math.max(0, (chin.x - link.x) * facing);
    hangFrom(link, ahead, { reach, row: chin.y + underAt(i) - behind * falls });
    if (before) {
      unbend(link, ahead, before);
    }

    [before, ahead] = [ahead, link];
  });

  // its end may hang over a step her face is not past yet
  boss.ribbonFloor = groundAt(game.terrain, ahead.x);
}

// set down somewhere else, it does not trail across the court after her
export const cutRibbon = (boss) => {
  boss.ribbon = null;
};
