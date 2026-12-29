import { ENEMY_SPRITES } from '../data/enemies/enemy-sprites.js';
import { floatingFrame } from './bosses/ap-drift.js';
import { wadingFrame } from './bosses/wading.js';
import { yieldingFrame } from './bosses/yield-frames.js';
import { inHisBreath, inHisStride } from './breath.js';
import { airFrame, fallenFrame, getupFrame, groundFrame } from './downed-animation.js';
import { isHovering } from './fighters/hover.js';
import { beatsWings, wingFrame } from './flier-frames.js';
import { drawnMove, moveFrame } from './move-frames.js';
import { droppingFrame } from './rope-drop-frame.js';
import { isReeling, lookOf, standingFrame } from './shield-frames.js';
import { lastFrame, play } from './strip-play.js';
import { ownFrame as soldierFrame } from './wall/stone-frames.js';
import { strideFrame as heavyStride } from './wall/stride.js';

// no sheet has a jump strip: a hop rises on the walk's knee-up frame and comes down on its stride
const HOP_RISE_FRAME = 1;
const HOP_FALL_FRAME = 0;
// a raider dropping out of the trees falls with its weapon raised, the first frame of its swing
const DROP_FRAME = 1;
// a flier on the ground has his wings folded
const FOLDED_TICKS = 13;

// a raider that drops in on a rope hangs from it, swaying, all the way down; one with an `airStrip`
// has a frame of his own for going up, or only for as long as he pushes off (`pushesOff`), and one for
// coming down
function hopFrame(fighter, sprite) {
  if (fighter.dropping && fighter.def.dropStrip) {
    return droppingFrame(fighter, sprite);
  }

  if (sprite.strips[fighter.def?.airStrip]) {
    return [fighter.def.airStrip, fighter.vy < (fighter.def.pushesOff ?? 0) ? 0 : 1];
  }

  if (fighter.dropping) {
    return ['attack', DROP_FRAME];
  }

  return ['walk', fighter.vy < 0 ? HOP_RISE_FRAME : HOP_FALL_FRAME];
}

// one who runs from what he saw is twice as fast on his feet
const SPOOKED_PACE = 3;

function strideFrame(fighter, sprite) {
  if (fighter.spooked) {
    return play(fighter, sprite, ['walk', SPOOKED_PACE, true]);
  }

  if (sprite.stride) {
    return heavyStride(fighter, sprite);
  }

  const pace = fighter.walkPace ?? sprite.pace?.walk ?? 6;
  const paced = play(fighter, sprite, ['walk', pace, true]);

  return inHisStride(fighter, sprite, paced);
}

function walkFrame(fighter, sprite) {
  const frame = strideFrame(fighter, sprite);
  if (fighter.walkDirection < 0) {
    frame[1] = lastFrame(sprite, 'walk') - frame[1];
  }

  return frame;
}

// a move's tick counts on once the tick is played, so the frame drawn is the one for the tick just
// played, the tick its hitbox and its cues (a boulder leaving his hand) were played on
function attackFrame(fighter, sprite) {
  if (beatsWings(fighter)) {
    return wingFrame(fighter, sprite);
  }

  return moveFrame(sprite, drawnMove(fighter), Math.max(0, fighter.moveTime - 1));
}

function flierFrame(fighter, sprite) {
  if (isHovering(fighter)) {
    return wingFrame(fighter, sprite);
  }

  return fighter.state === 'walk'
    ? walkFrame(fighter, sprite)
    : play(fighter, sprite, ['perch', FOLDED_TICKS, true]);
}

function idleFrame(fighter, sprite) {
  if (fighter.def?.flies) {
    return flierFrame(fighter, sprite);
  }

  const paced = play(fighter, sprite, ['idle', sprite.pace?.idle ?? 9, true]);

  return inHisBreath(fighter, sprite, paced);
}

const stepFrame = (fighter, sprite) =>
  fighter.def?.flies ? flierFrame(fighter, sprite) : walkFrame(fighter, sprite);

function hurtFrame(fighter, sprite) {
  const strip = isReeling(fighter, sprite) ? ['reel', 11, false] : ['hurt', 4, false];

  return play(fighter, sprite, strip);
}

const FRAME_BY_STATE = {
  // one may wait otherwise than his own idle does (sim/gallop/waits.js)
  idle: (fighter, sprite) =>
    fighter.waits ?? standingFrame(fighter, sprite) ?? idleFrame(fighter, sprite),

  walk: (fighter, sprite) => standingFrame(fighter, sprite) ?? stepFrame(fighter, sprite),
  attack: attackFrame,
  hurt: hurtFrame,
  air: hopFrame,
  juggle: airFrame,
  down: groundFrame,
  getup: getupFrame,

  ko: fallenFrame,
};

// a raider's other look plays its own strips, named as the sheet has them (neak-pean-sheets.js)
const frameInLook = ({ strips }, [name, frame]) => [strips[name].drawn ?? name, frame];

// what one who is posed, wades, floats or yields plays in place of what any other enemy would, or null
function ownFrame(fighter, sprite) {
  if (fighter.duel?.pose) {
    return fighter.duel.pose;
  }

  if (fighter.posed) {
    return fighter.posed;
  }

  if (fighter.def?.wades) {
    return wadingFrame(fighter);
  }

  if (fighter.def?.floats) {
    return floatingFrame(fighter, sprite);
  }

  return fighter.yielding ? yieldingFrame(fighter.yielding) : soldierFrame(fighter, sprite);
}

// [strip name, frame] for an enemy drawn from a sprite sheet
export function enemyAnimation(fighter, sprite) {
  const own = ownFrame(fighter, sprite);
  const frameFor = FRAME_BY_STATE[fighter.state] || FRAME_BY_STATE.idle;
  const look = sprite.looks?.[lookOf(fighter)];

  return own ?? (look ? frameInLook(look, frameFor(fighter, look)) : frameFor(fighter, sprite));
}

export function enemySpriteFrame(fighter) {
  const sprite = ENEMY_SPRITES[fighter.def.sprite];

  return sprite ? enemyAnimation(fighter, sprite) : null;
}
