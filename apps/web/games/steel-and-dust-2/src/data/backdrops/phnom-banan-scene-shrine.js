import { CLIFF_FRONTS, CLIFF_LAYERS, CLIFF_PLATE } from './phnom-banan-scene-cliff.js';

// where the hill closes over the road: the cave's own pictures start on this line, behind the rock of
// the cliff that stands before it, and the valley stays outside; half way down the fall they end
// again, or the slow ones would still stand before the Deep and the towers
const MOUTH = -20;
const FALL = 1302;

const inside = (name, parallax) => ({
  name,
  parallax,
  anchor: 'zone',
  once: true,
  within: [MOUTH, FALL],
  ride: false,
});

// the drip shrine on the road's own plane, set back on its kerb: its candles burn and a drop falls
// into the bowl
const SHRINE = {
  ...inside('shrine-drip', 1),
  shiftX: 570,
  flow: { name: 'shrine-drip-flow', x: 44, y: 89, frames: 8, period: 5 },
};

// the valley's slow layers would drift on into the cave: they stay outside
const outside = (layer) => (layer.parallax < 1 ? { ...layer, within: [-Infinity, MOUTH] } : layer);

export const SHRINE_SCENE = {
  plate: CLIFF_PLATE,
  grade: { multiply: ['mint', 0.08], sun: ['day', 0.05, 'left'] },
  layers: [
    ...CLIFF_LAYERS.map(outside),
    inside('shrine-haze', 0.1),
    inside('shrine-hall', 0.42),
    inside('shrine-falls', 0.8),
    // the lower gallery seen through the hollows, and the diggers' end in its own lamp light
    { ...inside('shrine-lower', 1), shiftX: 480 },
    { ...inside('shrine-diggers', 1), shiftX: 884 },
    // the torn hole over the terraces, where the day comes in
    { ...inside('shrine-torn-roof', 1), shiftX: 250 },
    SHRINE,
  ],
  fronts: [...CLIFF_FRONTS],
  ambient: [],
};
