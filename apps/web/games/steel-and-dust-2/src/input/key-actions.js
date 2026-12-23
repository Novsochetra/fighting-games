export const KEY_ACTIONS = {
  ArrowLeft: 'left',
  KeyA: 'left',
  ArrowRight: 'right',
  KeyD: 'right',
  ArrowUp: 'up',
  KeyW: 'up',
  ArrowDown: 'down',
  KeyS: 'down',
  KeyJ: 'light',
  KeyZ: 'light',
  KeyK: 'heavy',
  KeyX: 'heavy',
  KeyL: 'ult',
  KeyU: 'ult',
  Space: 'jump',
  KeyC: 'jump',
  ShiftLeft: 'dash',
  ShiftRight: 'dash',
  KeyP: 'pause',
  Escape: 'pause',
  KeyH: 'debug',
  KeyM: 'mute',
  Digit1: 'weapon1',
  Digit2: 'weapon2',
  Digit3: 'weapon3',
  Digit4: 'weapon4',
  Digit0: 'fillUlt',
};

// a keyboard shared by two: the second player takes the arrows and the keys round them, and the
// first keeps the rest
export const PARTNER_KEY_ACTIONS = {
  ArrowLeft: 'left',
  ArrowRight: 'right',
  ArrowUp: 'up',
  ArrowDown: 'down',
  Numpad1: 'light',
  Comma: 'light',
  Numpad2: 'heavy',
  Period: 'heavy',
  Numpad3: 'ult',
  Slash: 'ult',
  Numpad0: 'jump',
  Enter: 'jump',
  NumpadEnter: 'jump',
  ShiftRight: 'dash',
  NumpadDecimal: 'dash',
  Backspace: 'pause',
};

export function actionForKey(code) {
  return KEY_ACTIONS[code] ?? null;
}

export function keyTarget(code, { game, seats }) {
  const shared = seats.usesKeys() && game.coop;
  if (shared && PARTNER_KEY_ACTIONS[code]) {
    return { input: game.coop.input, action: PARTNER_KEY_ACTIONS[code] };
  }

  const action = actionForKey(code);

  return action ? { input: game.input, action } : null;
}
