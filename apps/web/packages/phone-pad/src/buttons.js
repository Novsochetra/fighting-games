// the buttons of the standard gamepad by name, at their index in its mapping, so a phone's pad
// reads in a game as any pad does
export const BUTTON_INDEX = {
  a: 0,
  b: 1,
  x: 2,
  y: 3,
  l: 4,
  r: 5,
  lt: 6,
  rt: 7,
  select: 8,
  start: 9,
  up: 12,
  down: 13,
  left: 14,
  right: 15,
};

export const BUTTON_COUNT = 17;

// Object.hasOwn is newer than the phones the games still run on (Safari 14)
export const isButtonName = (name) => Object.prototype.hasOwnProperty.call(BUTTON_INDEX, name);

// one bit per button held, as the phone sends it
export function withButton(mask, name, on) {
  const bit = 1 << BUTTON_INDEX[name];

  return on ? mask | bit : mask & ~bit;
}

export const isHeld = (mask, index) => (mask & (1 << index)) !== 0;
