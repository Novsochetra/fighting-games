// how Neak Pean's air is written: rows are the screen's (the road's line is 184), x an offset from
// the zone's left wall
export const row = (rise) => 184 - rise;

export const frames = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

export const loops = (plane, ...list) => ({ kind: 'loops', plane, loops: list.flat() });

export const movers = (plane, ...list) => ({ kind: 'npLife', plane, movers: list.flat() });

export const lights = (plane, ...list) => ({
  kind: 'lightSprites',
  plane,
  lights: list.flat(),
  ride: false,
});

// each shaft's picture, and how far its middle stands right of the middle of its own top
const LEAN = {
  green: 45,
  'green-thin': 29,
};

// a beam let in at (`x`, `y`), the middle of its top; it falls to the right
export const shaft = (name, x, y, { alpha = 0.8, pulse = 520, parallax = 1 } = {}) => ({
  name: `air-shaft-${name}`,
  x: x + LEAN[name],
  y,
  alpha,
  pulse,
  parallax,
});

export const HIDE_TELL = { kind: 'hideTell', plane: 'front' };

// the pictures an air plays from the dressing's folder, which have to be named to be loaded
export function dressNamesOf(effects) {
  const found = new Set();
  const look = (value) => {
    if (typeof value === 'string') {
      if (value.startsWith('dress/')) {
        found.add(value);
      }
    } else if (value && typeof value === 'object') {
      Object.values(value).forEach(look);
    }
  };

  look(effects);

  return [...found];
}

export const air = (ambient, extra = {}) => ({
  fx: dressNamesOf([ambient, extra]),
  ambient,
  ...extra,
});
