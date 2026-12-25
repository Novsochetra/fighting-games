const ON_GROUND = ['walk', 'fly', 'swim'];
export const IN_SPACE = ['orbit', 'star', 'ship'];
const FREE_SPACE_BAR = ['early', 'orbit', 'star', 'map'];

const SHORTCUTS = [
  { code: 'KeyF', on: ON_GROUND, command: 'fly' },
  { code: 'KeyL', on: ON_GROUND, command: 'lamp' },
  { code: 'KeyE', on: ['walk'], command: 'study' },
  { code: 'KeyV', on: ON_GROUND, command: 'view' },
  { code: 'KeyT', on: ON_GROUND, command: 'takeOff' },
  { code: 'KeyT', on: IN_SPACE, command: 'land' },
  { code: 'KeyL', on: IN_SPACE, command: 'land' },
  { code: 'KeyG', on: [...IN_SPACE, 'map'], command: 'ship' },
  { code: 'KeyW', on: ['orbit', 'star'], command: 'board' },
  { code: 'KeyM', command: 'map' },
  { code: 'KeyP', command: 'play' },
  { code: 'Space', on: FREE_SPACE_BAR, command: 'play' },
  { code: 'Enter', command: 'mainButton' },
  { code: 'Equal', command: 'zoomIn' },
  { code: 'Minus', command: 'zoomOut' },
  { code: 'BracketRight', command: 'faster' },
  { code: 'BracketLeft', command: 'slower' },
  { code: 'Period', command: 'nextMoment' },
  { code: 'Comma', command: 'lastMoment' },
  { code: 'KeyO', command: 'customize' },
  { code: 'KeyN', command: 'sound' },
  { code: 'KeyK', command: 'guide' },
  { code: 'Slash', command: 'guide' },
  { code: 'KeyH', command: 'hide' },
  { code: 'KeyC', command: 'photo' },
  { code: 'Escape', command: 'close' },
];

const PHOTO_SHORTCUTS = {
  KeyC: 'photo',
  Escape: 'photo',
  Space: 'shoot',
  Enter: 'shoot',
  Equal: 'lensIn',
  Minus: 'lensOut',
};

function situationOnGround({ fly, swim }) {
  if (fly) {
    return 'fly';
  }

  return swim ? 'swim' : 'walk';
}

export function situationOf({ mode, ground, isBorn, isStarAlone, isPhotoOpen }) {
  if (isPhotoOpen) {
    return 'photo';
  }

  if (mode === 'ground') {
    return situationOnGround(ground);
  }

  if (mode === 'deep') {
    return 'ship';
  }

  if (mode === 'cosmic' || (mode === 'orbit' && !isBorn)) {
    return 'early';
  }

  return mode === 'orbit' && isStarAlone ? 'star' : mode;
}

function numbered(code, situation, isPanelOpen) {
  const number = Number(code.match(/^Digit([1-9])$/)?.[1]);

  if (!number) {
    return null;
  }

  if (isPanelOpen) {
    return { command: 'tab', number };
  }

  return IN_SPACE.includes(situation) ? { command: 'world', number } : null;
}

function commandOf(code, situation) {
  if (situation === 'photo') {
    return PHOTO_SHORTCUTS[code] ? { command: PHOTO_SHORTCUTS[code] } : null;
  }

  const found = SHORTCUTS.find(
    (shortcut) => shortcut.code === code && (!shortcut.on || shortcut.on.includes(situation)),
  );

  return found ? { command: found.command } : null;
}

export function shortcutFor(code, { situation, isPanelOpen, isGuideOpen, isTwice }) {
  const found = commandOf(code, situation);

  if (isGuideOpen) {
    return found?.command === 'guide' ? found : null;
  }

  if (code === 'Space' && isTwice && situation === 'walk') {
    return { command: 'fly' };
  }

  return found ?? numbered(code, situation, isPanelOpen);
}
