import { breathing, sceneOf, waterGlints } from './tonle-sap-scene-make.js';

const LEFT = -96;
const { standing, water } = sceneOf(LEFT);
const at = (x) => LEFT + x;

const WATER = { width: 960, sides: [-1, 1] };
const STANDING = [
  ['wreck-heart', 390, -5],
  ['wreck-block-round', 440, 149],
  ['wreck-block-vent', 636, 153],
  ['wreck-hanging-plate', 742, -13],
];

// what runs down through the broken roof, and the bare ends of its cables
const DRIPS = [
  { x: at(222), y: 34, fall: 46 },
  { x: at(364), y: 34, fall: 149 },
  { x: at(722), y: 26, fall: 160 },
  { x: at(838), y: 18, fall: 157 },
];
const BARE_ENDS = [
  { x: at(364), y: 62 },
  { x: at(903), y: 64 },
];

export const WRECK_SCENE = {
  plate: { name: 'ts-wreck-far', parallax: 0.03, shiftX: -12 },
  layers: [
    ...water('wreck-water-back', { ...WATER, top: 184, period: 280 }),
    ...standing(STANDING),
  ],
  fronts: water('wreck-water-front', { ...WATER, top: 198, period: 230 }),
  // the rain of the open water comes in under the last of the roof
  airBlend: 200,
  ambient: [
    breathing('back', [{ name: 'ts-wreck-ember', x: at(565), y: 63, period: 44 }]),
    { kind: 'trickle', plane: 'behind', drops: true, drift: 1, emitters: DRIPS },
    {
      kind: 'sparks',
      plane: 'behind',
      drift: 1,
      period: 420,
      burst: 14,
      count: 5,
      emitters: BARE_ENDS,
    },
    ...waterGlints(LEFT, { spans: [[390, 860]], color: 'wreckGlints' }),
  ],
};
