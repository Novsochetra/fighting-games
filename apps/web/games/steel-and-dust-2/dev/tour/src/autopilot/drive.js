import { pressAction, releaseAction } from '../../../../../../packages/input/src/actions.js';
import { isYielding } from '../../../../src/sim/bosses/yield.js';
import { heroesOf } from '../../../../src/sim/coop/heroes.js';
import { keptIn } from '../../../../src/sim/fighters/arena-bounds.js';
import { releaseAll } from '../../../../src/sim/input/create-input.js';
import { exitWaiting, isRiding } from '../../../../src/sim/stage/exits.js';
import { currentZone } from '../../../../src/sim/stage/mission.js';
import { placeHero } from '../timeline/seek.js';
import { foesHealth, knockOutFoes, standingFoes } from './foes.js';
import { toppleComing } from './shores.js';
import { steer } from './steer.js';

const PROGRESS = 6;
const NUDGE = 40;
// a jump held this long goes its full height
const JUMP_HOLD = 12;
// a raider out of the hero's reach never takes a hit, and the tour must still go on
const STALL_TICKS = 600;
// the hero waits at a zone's closed edge for its next wave; nothing there is to step past
const EDGE = 40;

export function createMemory() {
  return { bestX: null, still: 0, stall: 0, health: 0, jumpHeld: 0, leftUp: new Set() };
}

// a lift, a falling bridge, a boss's end seen out on his screen, or the end of the road, which the game
// itself runs him off
const isKeptWaiting = (game) =>
  exitWaiting(game) ||
  isRiding(game) ||
  Boolean(toppleComing(game)) ||
  isYielding(game) ||
  game.clearTime > 0;

// only the road counts: a fight, or a wait, holds the hero on purpose
function trackProgress(game, memory) {
  const hero = game.player;
  const held = standingFoes(game).length > 0 || isKeptWaiting(game);
  if (
    held ||
    memory.bestX === null ||
    hero.x > memory.bestX + PROGRESS ||
    hero.x < memory.bestX - 200
  ) {
    memory.bestX = hero.x;
    memory.still = 0;
    return;
  }

  memory.still++;
}

function trackFight(game, memory, quickFights) {
  const health = foesHealth(game);
  memory.stall = health > 0 && health >= memory.health ? memory.stall + 1 : 0;
  memory.health = health;
  if (health > 0 && (quickFights || memory.stall > STALL_TICKS)) {
    knockOutFoes(game);
    memory.stall = 0;
  }
}

// the tour watches the road, not the hero's health: every Shade is kept on its feet
export function keepAlive(game) {
  for (const hero of heroesOf(game)) {
    if (hero.state !== 'ko') {
      hero.hp = hero.maxHp;
    }
  }

  game.lives = Math.max(game.lives, 2);
}

// a zone with a way down in it is closed behind that: he waits there for raiders he outran
const isPastExit = ({ exit }, x) => Boolean(exit) && x > exit.x + exit.width;

function stepPast(game, memory) {
  const hero = game.player;
  // a zone that keeps its fight inside the picture closes its edge sooner
  const atEdge = game.arena && hero.x > Math.min(game.arena.right, keptIn(game).max) - EDGE;
  if (atEdge || isPastExit(currentZone(game), hero.x)) {
    return null;
  }

  const from = hero.x;
  placeHero(game, hero.x + NUDGE);
  memory.still = 0;

  return from;
}

function applyIntent(input, intent, memory) {
  input.held.right = intent.move > 0;
  input.held.left = intent.move < 0;

  if (intent.jump && memory.jumpHeld === 0) {
    pressAction(input, 'jump');
    memory.jumpHeld = JUMP_HOLD;
  } else if (memory.jumpHeld > 0 && --memory.jumpHeld === 0) {
    releaseAction(input, 'jump');
  }

  if (intent.light) {
    pressAction(input, 'light');
  } else {
    releaseAction(input, 'light');
  }
}

export function drive(game, memory, { quickFights }) {
  if (game.mode !== 'play') {
    return null;
  }

  trackProgress(game, memory);
  // a boss who waits at a ride's end is on the screen all the way up to him
  if (!isRiding(game)) {
    trackFight(game, memory, quickFights);
  }

  const intent = steer(game, memory, currentZone(game));
  const stuckAt = intent.nudge ? stepPast(game, memory) : null;

  applyIntent(game.input, intent, memory);

  return stuckAt;
}

export function letGo(game) {
  releaseAll(game.input);
}
