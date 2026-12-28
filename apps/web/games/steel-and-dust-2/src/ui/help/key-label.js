export const keycap = (label) => `<kbd class="k">${label}</kbd>`;

const BUTTONS = {
  touch: { J: 'ATTACK', K: 'HEAVY', L: 'ULT', Space: 'JUMP', Shift: 'DASH' },
  keys: {},
  pad: { J: 'X', K: 'Y', L: 'RB', Space: 'A', Shift: 'B' },
};

const KEY = /\b(J|K|L|Space|Shift)\b/g;

// moves are written with keyboard keys; a player on a touch screen or a gamepad reads the names of
// the buttons they have
export const buttonWords = (text, device) =>
  text.replace(KEY, (key) => BUTTONS[device][key] ?? key);

export function deviceOf(ui) {
  if (ui.lastInput === 'pad') {
    return 'pad';
  }

  return ui.isTouchOn() ? 'touch' : 'keys';
}
