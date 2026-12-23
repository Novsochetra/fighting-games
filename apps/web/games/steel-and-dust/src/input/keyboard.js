import { releaseAll } from '../sim/input/create-input.js';
import { pressAction, releaseAction } from '../../../../packages/input/src/actions.js';
import { keyTarget } from './key-actions.js';

function hasModifier(event) {
  return event.metaKey || event.ctrlKey || event.altKey;
}

// a player typing their name types it: the keys go to the field, not the game or its menus, but
// Escape still backs out of the panel
function handleTyping(event, menus) {
  if (event.code === 'Escape') {
    event.target.blur();
    menus.handleKey(event);
  }
}

const isTyping = (event) => !!event.target?.matches?.('input, textarea');

export function handleKeyDown(event, { game, menus, ui, seats }) {
  ui.noteInput('key');
  if (isTyping(event)) {
    handleTyping(event, menus);
    return;
  }

  if (event.code === 'KeyM' && !event.repeat) {
    game.input.pressed.mute = true;
    return;
  }

  if (menus.isOpen()) {
    menus.handleKey(event);
    return;
  }

  const target = keyTarget(event.code, { game, seats });
  if (!target) {
    return;
  }

  if (!hasModifier(event)) {
    event.preventDefault();
  }

  pressAction(target.input, target.action, event.repeat);
}

export function installKeyboard(target, { game, audio, menus, ui, seats }) {
  target.addEventListener('keydown', (event) => {
    audio.unlock();
    handleKeyDown(event, { game, menus, ui, seats });
  });
  target.addEventListener('keyup', (event) => {
    const key = keyTarget(event.code, { game, seats });
    if (key) {
      releaseAction(key.input, key.action);
    }
  });
  target.addEventListener('blur', () => {
    releaseAll(game.input);
    if (game.coop) {
      releaseAll(game.coop.input);
    }
  });
}
