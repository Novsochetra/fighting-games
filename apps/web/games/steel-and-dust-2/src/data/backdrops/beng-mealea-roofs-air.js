import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';
import { LAST_GALLERY } from './beng-mealea-roofs-last.js';
import { ROOFS_LOOPS, ROOFS_RINGS } from './beng-mealea-roofs-loops.js';

const painted = { blend: 'source-over', solid: true };

// egrets go home over the trees, and a butterfly has found the great fig
const egrets = (from, to, y, start) => ({
  ...{ frames: numbered('crossing-egrets', 4), period: 8, parallax: 0.3, ...painted },
  ...{ from, to, y, start, speed: 0.7, every: 2600 },
});
const ON_THE_WING = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'back',
  trails: [egrets(-80, 640, 48, 60), egrets(640, -80, 66, 1360)],
};

const flutter = (from, to, y, start) => ({
  ...{ frames: numbered('field-flutter-gold', 8), period: 5, ...painted },
  ...{ from, to, y, start, speed: 0.42, every: 2300 },
});
const FLUTTERING = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'behind',
  trails: [flutter(290, 660, 94, 80), flutter(1130, 700, 98, 400)],
};

const falling = (name) => numbered(`field-leaf-${name}`, 6);
const LEAVES = {
  ...{ kind: 'leaves', plane: 'front', count: 5, drift: 1, wind: 0.5 },
  pictures: [falling('ochre'), falling('rust'), falling('ochre')],
};

const LAMP = { x: 984, foot: 129 };
const WITH_LAMP = { whenReady: true, flicker: 0.1 };

export const ROOFS_AIR = [
  ON_THE_WING,
  lights('road', [
    // the fire at the camp, and the two candles under the roofs
    { name: 'halo-lamp', x: 806, y: 78, alpha: 0.5, flicker: 0.16 },
    { name: 'halo-lamp-small', x: 566, y: 157, alpha: 0.5, flicker: 0.16 },
    { name: 'halo-lamp-small', x: 792, y: 158, alpha: 0.5, flicker: 0.16 },
  ]),
  { kind: 'loops', plane: 'road', loops: ROOFS_LOOPS },
  ROOFS_RINGS,
  ...LAST_GALLERY,
  { kind: 'motes', plane: 'front', count: 7, drift: 0.6, top: 40, bottom: 176 },
  LEAVES,
  FLUTTERING,
  // the lamp that lights by itself, once the last raider has fallen
  lights('front', [
    { name: 'dress/roofs-lamp-2', ...LAMP, y: LAMP.foot - 40, alpha: 1, ...WITH_LAMP, flicker: 0 },
    { name: 'halo-lamp', x: LAMP.x, y: LAMP.foot - 68, alpha: 0.42, ...WITH_LAMP },
  ]),
];
