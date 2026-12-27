import { BUFFER_TICKS, DOUBLE_TAP_TICKS, FRESH_DIRECTION_TICKS } from '../../config.js';
import { heroesOf, inputOf } from '../coop/heroes.js';

function bufferAction(game, input, action) {
  const { tickCount } = game;
  Object.assign(input.buffer, {
    action,
    ttl: BUFFER_TICKS,
    up: !!input.held.up,
    down: !!input.held.down,
    direction: 0,
    upNew: tickCount - input.upPressedAt <= FRESH_DIRECTION_TICKS,
    downNew: tickCount - input.downPressedAt <= FRESH_DIRECTION_TICKS,
  });
}

function trackDirectionPresses(game, input) {
  const { tickCount } = game;
  if (input.held.up && !input.upWasHeld) {
    input.upPressedAt = tickCount;
  }

  if (input.held.down && !input.downWasHeld) {
    input.downPressedAt = tickCount;
  }

  input.upWasHeld = !!input.held.up;
  input.downWasHeld = !!input.held.down;
}

function checkDoubleTap(game, input, direction) {
  const { tickCount } = game;
  const tap = input.lastTap;
  if (tap.direction === direction && tickCount - tap.time <= DOUBLE_TAP_TICKS) {
    bufferAction(game, input, 'dash');
    input.buffer.direction = direction;
    tap.time = -99;
  } else {
    tap.direction = direction;
    tap.time = tickCount;
  }
}

// later presses win, so up and heavy pressed together is a launcher, not a jump
function readHeroInput(game, input) {
  const { pressed } = input;
  trackDirectionPresses(game, input);
  if (pressed.up || pressed.jump) {
    bufferAction(game, input, 'jump');
  }

  if (pressed.dash) {
    bufferAction(game, input, 'dash');
  }

  if (pressed.left) {
    checkDoubleTap(game, input, -1);
  }

  if (pressed.right) {
    checkDoubleTap(game, input, 1);
  }

  for (const action of ['light', 'heavy', 'ult']) {
    if (pressed[action]) {
      bufferAction(game, input, action);
    }
  }
}

export function readInput(game) {
  for (const hero of heroesOf(game)) {
    readHeroInput(game, inputOf(game, hero));
  }
}

// touch: holding ATTACK keeps the light string going
export function repeatHeldAttack(game) {
  const { autoAttack } = game.input;
  if (!autoAttack.on || !game.settings.holdToCombo || game.mode !== 'play') {
    return;
  }

  const held = game.tickCount - autoAttack.since;
  if (held > 16 && held % 7 === 0) {
    game.input.pressed.light = true;
  }
}

export function expireBuffer(buffer) {
  if (buffer.ttl > 0 && --buffer.ttl === 0) {
    buffer.action = null;
  }
}

const isReelingIn = ({ state, move, moveTime }) =>
  state === 'attack' && Boolean(move?.reelsIn) && moveTime <= move.startup;

// the hero cannot act in a hit's freeze or while his chain comes in, so a press made on impact waits
// it out; aging it there let the freeze eat the buffer and dropped the next move of a string
export function ageBuffer(game) {
  for (const hero of heroesOf(game)) {
    if (hero.hitstop <= 0 && !isReelingIn(hero)) {
      expireBuffer(inputOf(game, hero).buffer);
    }
  }
}
