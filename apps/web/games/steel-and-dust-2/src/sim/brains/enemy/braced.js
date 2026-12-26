import { heroNear } from '../../coop/heroes.js';
import { jump } from '../../fighters/actions.js';
import { plantBoard } from '../../fighters/board-bearer.js';
import { GRAVITY } from '../../fighters/physics.js';
import { floorBelow, groundAt } from '../../stage/terrain.js';
import { lipAhead } from './hop.js';
import { standStill, walk } from './movement.js';

// how near he comes before he sets his board down
const MEETS_AT = 118;
// with a hero this far under him he does not wait up there: he hurries to the edge, at this many times
// his walk and with his feet this many ticks a frame, looks for a beat and leaps down
const ABOVE = 32;
const HURRIES = { speed: 4, pace: 2.5 };
const EDGE = 14;
const LOOKS = 7;
// he comes down this far before the hero, and no further than that past the edge
const BEFORE_HIM = 48;
const PAST_EDGE = { least: 20, most: 64 };
const LEAP_VY = -3.4;
// down there the hero has seen him come, so he stands behind his board no longer than this
const AFTER_LEAP = 30;

function isFarBelow(game, raider) {
  const hero = heroNear(game, raider.x);
  const footing = hero.airborne ? floorBelow(game.terrain, hero.x, hero.y) : hero.y;

  return footing - raider.y > ABOVE;
}

const comesToLook = (game, raider) =>
  Boolean(raider.ai.braces) && !raider.ai.braced && !raider.ai.leapt && isFarBelow(game, raider);

export function paceEntry(game, raider) {
  if (!comesToLook(game, raider)) {
    return 1;
  }

  raider.walkPace = HURRIES.pace;

  return HURRIES.speed;
}

function leapDown(game, raider, { edge, side }) {
  const past = (heroNear(game, raider.x).x - side * BEFORE_HIM - edge) * side;
  const toX = edge + side * Math.min(PAST_EDGE.most, Math.max(PAST_EDGE.least, past));
  const drop = groundAt(game.terrain, toX) - raider.y;
  const ticks = (-LEAP_VY + Math.sqrt(LEAP_VY ** 2 + 2 * GRAVITY * drop)) / GRAVITY;

  jump(game, raider, { vy: LEAP_VY, vx: (toX - raider.x) / ticks });
  Object.assign(raider.ai, { leapt: true, braces: AFTER_LEAP });
  raider.walkPace = null;
}

function comeToLook(game, raider) {
  const side = Math.sign(heroNear(game, raider.x).x - raider.x) || raider.facing;
  const edge = lipAhead(game.terrain, raider, side, EDGE);
  if (edge === null) {
    walk(raider, side * raider.facing, paceEntry(game, raider));

    return;
  }

  const { ai } = raider;
  ai.looks = (ai.looks ?? 0) + 1;
  standStill(raider);
  if (ai.looks === 1) {
    game.io.sfx('voiceHurt', false, { x: raider.x, rate: raider.def.voicePitch || 1 });
  } else if (ai.looks > LOOKS) {
    leapDown(game, raider, { edge, side });
  }
}

// the first of his kind (`braces` on his wave) is shown off before he fights: he comes up, down off a
// ledge if need be, and stands behind his board for that many ticks. True while he does
export function standBraced(game, raider, distance) {
  if (comesToLook(game, raider)) {
    comeToLook(game, raider);

    return true;
  }

  const { ai } = raider;
  if (!ai.braces || (!ai.braced && distance > MEETS_AT)) {
    return false;
  }

  if (!ai.braced) {
    ai.braced = true;
    plantBoard(game, raider);
  }

  ai.braces--;
  standStill(raider);

  return true;
}
