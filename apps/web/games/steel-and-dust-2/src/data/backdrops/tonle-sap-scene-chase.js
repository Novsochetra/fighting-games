import { bobOfBoat } from '../missions/specs/13-tonle-sap-boats.js';
import { halfWay, sceneOf, waterGlints } from './tonle-sap-scene-make.js';

const LEFT = -100;
const { standing, water } = sceneOf(LEFT);

// what each boat is, and what lies on it
const BOATS = {
  marketRaft: [['chase-market-raft', -46, 175]],
  longboat: [['chase-longboat', 190, 165]],
  rowingBoat: [['chase-rowing-boat', 596, 188]],
  cargoBoat: [
    ['chase-cargo-boat', 700, 120],
    ['chase-tyres', 800, 159],
    ['chase-can-red', 912, 166],
  ],
  buoy: [['chase-buoy', 978, 142]],
  ship: [
    ['chase-ship', 1034, 68],
    ['chase-chest', 1254, 151],
    ['chase-lantern', 1237, 150, { lights: [[6, 13]] }],
  ],
  mine: [['chase-mine', 1350, 186]],
  ram: [['chase-raider-ram', 1378, 164]],
  log: [['chase-log', 1482, 182]],
};

// the market's last raft lies on this lake's water, or that would come in over it
const LAST_RAFT = [
  ['raft-short', -160, 176],
  ['pots', -144, 152],
  ['oil-lamp', -86, 150],
];

const onTheSwell = (boat, pieces) =>
  standing(pieces).map((piece) => ({ ...piece, ...bobOfBoat(boat) }));

const afloat = Object.entries(BOATS).flatMap(([boat, pieces]) => onTheSwell(boat, pieces));

// what stands on the lake's bed, the first trees of the drowned forest at its end
const STANDING = [
  ['chase-platform', 440, 88],
  ['chase-snag-turned', 1510, 25],
];
const IN_THE_WATER = [['chase-fish-fence', 1446, 161]];

export const CHASE_SCENE = {
  plate: { name: 'ts-chase-far', parallax: 0.021, shiftX: -9 },
  layers: [
    ...halfWay('ts-chase-middle', { width: 600, top: 119, shiftX: -30 }),
    ...standing(STANDING),
    ...water('chase-water-back', { width: 1632, top: 172, sides: [-1, 1], period: 260 }),
    ...standing(IN_THE_WATER),
    ...onTheSwell('lastRaft', LAST_RAFT),
    ...afloat,
  ],
  fronts: water('chase-water-front', { width: 1632, top: 198, sides: [-1, 1], period: 210 }),
  ambient: waterGlints(LEFT, {
    spans: [
      [0, 440],
      [590, 980],
      [1040, 1540],
    ],
    color: 'slateGlints',
  }),
};
