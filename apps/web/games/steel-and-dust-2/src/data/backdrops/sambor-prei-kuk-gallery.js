import { plate } from './sambor-prei-kuk-layers.js';
import { fireLight, lampsBehind, lanternLight, torchLight } from './sambor-prei-kuk-lamps.js';

// the drift's lamp and the candle at the leaf stone, on the wall the hoist climbs
const lamp = (x, row, alpha = 0.7) => ({
  name: 'lamp-halo',
  x,
  y: row - 32,
  alpha,
  flicker: 0.22,
});

const GALLERY_LIGHTS = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    { name: 'dig-day-wide', x: 196, y: 0, alpha: 0.5, flicker: 0.06 },
    { name: 'dig-day-wide', x: 196, y: 0, alpha: 0.22, pulse: 520 },
    lamp(70, 110),
    { name: 'candle-halo', x: 189, y: 50, alpha: 0.3, flicker: 0.3 },
    { name: 'lamp-pool', x: 70, y: 130, alpha: 0.5, flicker: 0.2 },
    { name: 'lamp-pool', x: 312, y: 124, alpha: 0.4, flicker: 0.2 },
  ],
};

// the fire and the torch on its floor and the lantern on its pole (specs/22-sambor-prei-kuk-gallery-dress.js)
const FLOOR_LAMPS = lampsBehind([
  ...fireLight(52, 184),
  ...torchLight(276, 184),
  ...lanternLight(312, 70),
]);

const GALLERY_AIR = [
  GALLERY_LIGHTS,
  FLOOR_LAMPS,
  {
    kind: 'coneMotes',
    plane: 'front',
    count: 14,
    cones: [{ x: 200, top: 0, bottom: 176, width: 110 }],
  },
  { kind: 'motes', plane: 'front', count: 12, drift: 1, top: 20, bottom: 186 },
];

export const GALLERY_SCENE = {
  plate: plate('back-dig'),
  grade: { multiply: ['dig', 0.1] },
  enemyTint: ['digShade', 0.15],
  layers: [],
  fronts: [
    {
      name: 'gallery-front',
      parallax: 1.2,
      anchor: 'zone',
      hang: { to: 110, amount: 4, period: 440 },
    },
    { name: 'gallery-front-low', parallax: 1.2, anchor: 'zone', offsetY: 152 },
  ],
  ambient: GALLERY_AIR,
};
