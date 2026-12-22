// the light each lamp of the dressing throws, as entries of a `lightSprites` effect: `x` is an offset
// from the zone's left wall, `floor` the screen row the lamp stands on (184 less the rise), and
// `strength` 1 underground and in shade, about half in the sun, where a full glow bleaches the flame
export const LAMP_FX = [
  ...['halo-torch', 'halo-fire', 'halo-lamp', 'halo-lantern', 'halo-candle'],
  ...['pool-torch', 'pool-lamp', 'pool-day', 'wash-torch', 'wash-lamp'],
  ...['shaft-short', 'shaft-day', 'motes-a', 'glint-row', 'water-wash'],
  ...['ring-1', 'ring-2', 'dust-wisp', 'dust-trickle'],
];

export const lightAt = (name, [x, y], alpha, flicker) => ({ name, x, y, alpha, flicker });

export const torchLight = (x, floor, strength = 1) => [
  lightAt('wash-torch', [x, floor - 70], 0.55 * strength, 0.18),
  lightAt('halo-torch', [x, floor - 64], 0.6 * strength, 0.2),
  lightAt('pool-torch', [x, floor - 5], 0.7 * strength, 0.15),
];

export const fireLight = (x, floor, strength = 1) => [
  lightAt('wash-torch', [x, floor - 58], 0.65 * strength, 0.18),
  lightAt('halo-fire', [x, floor - 56], 0.65 * strength, 0.22),
  lightAt('pool-torch', [x, floor - 5], 0.8 * strength, 0.18),
];

export const candlesLight = (x, floor, strength = 1) => [
  lightAt('halo-lamp', [x, floor - 28], 0.55 * strength, 0.16),
  lightAt('pool-lamp', [x, floor - 4], 0.7 * strength, 0.14),
];

export const candleLight = (x, floor, strength = 1) => [
  lightAt('halo-candle', [x, floor - 19], 0.65 * strength, 0.2),
];

// a niche in a face, named by the row of its picture's top
export const nicheLight = (x, top, strength = 1) => [
  lightAt('halo-lamp', [x, top - 6], 0.7 * strength, 0.16),
];

// a lantern's light swings with it, there and back over its six frames
const swinging = (left, top) => ({ sway: { reach: 4, period: 96, hangs: [left, top] } });

// the lantern that swings: `top` is the row its rope hangs from
export const lanternLight = (x, top, strength = 1) => [
  { ...lightAt('halo-lantern', [x, top + 4], 0.75 * strength, 0.12), ...swinging(x - 13, top) },
  lightAt('wash-lamp', [x, top - 2], 0.6 * strength, 0.12),
];

// the same on its pole, whose picture is 40 wide with the lantern under the arm's end
export const lanternPostLight = (x, floor, strength = 1) => [
  {
    ...lightAt('halo-lantern', [x + 3, floor - 45], 0.75 * strength, 0.12),
    ...swinging(x - 20, floor - 44),
  },
  lightAt('pool-lamp', [x + 2, floor - 4], 0.6 * strength, 0.12),
];

// the spirit house on its knoll between its two rows of candles
export const spiritHouseLight = (x, floor, strength = 1) => [
  ...candlesLight(x - 22, floor, strength),
  ...candlesLight(x + 22, floor, strength),
  lightAt('wash-lamp', [x, floor - 58], 0.6 * strength, 0.1),
];

export const lampsOf = (lights) => ({ kind: 'lightSprites', plane: 'front', ride: false, lights });

// the same light on the road alone, behind whoever stands before the lamp, so that a dark hood stays dark
export const lampsBehind = (lights) => ({ ...lampsOf(lights), plane: 'behind' });
