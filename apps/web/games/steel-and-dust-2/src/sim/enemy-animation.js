import { ENEMY_SPRITES } from '../data/enemies/enemy-sprites.js';
import { floatingFrame } from './bosses/ap-drift.js';
import { wadingFrame } from './bosses/wading.js';
import { airFrame, fallenFrame, getupFrame, groundFrame } from './downed-animation.js';
import { isReeling, lookOf, standingFrame } from './shield-frames.js';
import { lastFrame, play, timelineFrame } from './strip-play.js';

// no sheet has a jump strip: a hop rises on the walk's knee-up frame and comes down on its stride
const HOP_RISE_FRAME = 1;
const HOP_FALL_FRAME = 0;
// a raider dropping out of the trees falls with its weapon raised, the first frame of its swing
const DROP_FRAME = 1;

// a raider that drops in on a rope hangs from it, swaying, all the way down; one with an `airStrip`
// has a frame of his own for going up, or only for as long as he pushes off (`pushesOff`), and one for
// coming down
function hopFrame(fighter, sprite) {
  if (fighter.dropping && fighter.def.dropStrip) {
    return play(fighter, sprite, [fighter.def.dropStrip, 8, true]);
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

function walkFrame(fighter, sprite) {
  const pace = fighter.spooked ? SPOOKED_PACE : (fighter.walkPace ?? sprite.pace?.walk ?? 6);
  const frame = play(fighter, sprite, ['walk', pace, true]);
  if (fighter.walkDirection < 0) {
    frame[1] = lastFrame(sprite, 'walk') - frame[1];
  }

  return frame;
}

// a move plays the strip it names, or the one named as it is, or the attack strip
export function stripForMove(sprite, move) {
  const own = move.strip ?? move.id;

  return sprite.strips[own] ? own : 'attack';
}

// a rush with its own strip (a lunge or a charge) keeps running through it; other strikes hold
function activeFrame({ move, moveTime }, { name, strike, last }) {
  if (!move.sustain || name === 'attack') {
    return strike;
  }

  return strike + (((moveTime - move.startup) >> 2) % (last - strike + 1));
}

// wind-up frames lead to the strike frame, which holds while the hitbox is out
function moveFrame(sprite, move, moveTime) {
  const name = stripForMove(sprite, move);
  if (move.frameAt && name === (move.strip ?? move.id)) {
    return [name, timelineFrame(move, moveTime)];
  }

  const strike = sprite.strips[name].strike ?? 0;
  if (moveTime < move.startup) {
    return [name, Math.floor((moveTime / move.startup) * strike)];
  }

  if (moveTime < move.startup + move.active) {
    return [name, activeFrame({ move, moveTime }, { name, strike, last: lastFrame(sprite, name) })];
  }

  const recovered = (moveTime - move.startup - move.active) / move.recovery;
  const last = lastFrame(sprite, name);

  return [name, Math.min(last, strike + 1 + Math.floor(recovered * (last - strike)))];
}

// a raider may draw a move from a strip of its own, and a road may time it otherwise (`timelines`)
function drawnMove({ def, move, timelines }) {
  const strip = def?.strips?.[move.id];
  const times = timelines?.[move.id];
  if (!strip && !times) {
    return move;
  }

  return { ...move, ...times, ...(strip && { strip }) };
}

// a move's tick counts on once the tick is played, so the frame drawn is the one for the tick just
// played, the tick its hitbox and its cues (a boulder leaving his hand) were played on
function attackFrame(fighter, sprite) {
  return moveFrame(sprite, drawnMove(fighter), Math.max(0, fighter.moveTime - 1));
}

// the frame a boss's move draws on tick `time` of it, for a cue played on that tick
export function moveFrameAt(fighter, time) {
  return moveFrame(ENEMY_SPRITES[fighter.def.sprite], drawnMove(fighter), time);
}

function hurtFrame(fighter, sprite) {
  const strip = isReeling(fighter, sprite) ? ['reel', 11, false] : ['hurt', 4, false];

  return play(fighter, sprite, strip);
}

const FRAME_BY_STATE = {
  // one may wait otherwise than his own idle does (sim/gallop/waits.js)
  idle: (fighter, sprite) =>
    fighter.waits ??
    standingFrame(fighter, sprite) ??
    play(fighter, sprite, ['idle', sprite.pace?.idle ?? 9, true]),

  walk: (fighter, sprite) => standingFrame(fighter, sprite) ?? walkFrame(fighter, sprite),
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

function ownFrame(fighter, sprite) {
  if (fighter.posed) {
    return fighter.posed;
  }

  if (fighter.def?.wades) {
    return wadingFrame(fighter);
  }

  return fighter.def?.floats ? floatingFrame(fighter, sprite) : null;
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
