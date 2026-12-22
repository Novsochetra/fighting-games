import { SKIN } from '../models/materials.js';
import { unit } from './colors.js';

// Three tones for each material: in shade, in half light, in full sun.
const SHARED = {
  metal: ['#332e47', '#574f69', '#8a8094'],
  dark: ['#1a172b', '#24203a', '#38334e'],
  white: ['#9e99b8', '#d9d4e0', '#fff7eb'],
  glow: ['#ed6b33', '#ffab4a', '#fff2c2'],
  plume: ['#c74742', '#f57a3d', '#ffab4a'],
  plumeInner: ['#ffab4a', '#ffcc6b', '#ffe69e'],
  plumeCore: ['#fff2c2', '#fffae6', '#ffffff'],
};

const PAINTS = {
  hanuman: {
    pattern: 1,
    camo: ['#6b6b8c', '#a6a6bd', '#eae8f0'],
    second: ['#3d4063', '#5c6187', '#8c92b4'],
    dome: ['#24203a', '#38334e', '#574f69'],
    canopy: ['#0f5a6e', '#2fa3ad', '#b4f0e4'],
    accent: ['#7a243d', '#bd383d', '#ed614d'],
  },
  naga: {
    pattern: 0,
    camo: ['#5f6c8a', '#9aa9c1', '#dce6f0'],
    second: ['#0e1636', '#1b2a5c', '#2f468a'],
    dome: ['#0e1636', '#1b2a5c', '#2f468a'],
    canopy: ['#6b2412', '#d65a1e', '#ffb054'],
    accent: ['#121d47', '#223575', '#3d5cb0'],
  },
  rahu: {
    pattern: 1,
    camo: ['#1f1d2b', '#353349', '#58556f'],
    second: ['#33225c', '#4a357c', '#6b4faa'],
    dome: ['#14131d', '#23212f', '#3a384c'],
    canopy: ['#4a1560', '#9a3cc0', '#f0a8ff'],
    accent: ['#4b3180', '#7a4cd0', '#b48cff'],
    glow: ['#6a2cf0', '#a05cff', '#d29cff'],
    plume: ['#5a2cc0', '#7a3ee6', '#9a58ff'],
    plumeInner: ['#8a50f0', '#a468ff', '#c48eff'],
    plumeCore: ['#b884ff', '#cf9fff', '#ecd2ff'],
  },
  garuda: {
    pattern: 2,
    camo: ['#9e99b8', '#d9d4e0', '#fff7eb'],
    second: ['#322f3c', '#4c4856', '#716c7b'],
    dome: ['#26242e', '#403d4a', '#66626f'],
    canopy: ['#14202e', '#2a4a66', '#86b8d0'],
    accent: ['#5e0f28', '#a81a36', '#e03a48'],
    glow: ['#e8321e', '#ff7a2e', '#ffe08a'],
    plume: ['#b8202a', '#f04a24', '#ff8a30'],
  },
  hongsa: {
    pattern: 3,
    camo: ['#4c6684', '#86a6c4', '#c8deee'],
    second: ['#283f5e', '#41648c', '#6a92bb'],
    dome: ['#22344f', '#38557a', '#587ca6'],
    canopy: ['#8a4a10', '#e09a1e', '#ffe27a'],
    accent: ['#8a4a10', '#d8901c', '#ffd35a'],
  },
};

const ORDER = [
  ...Object.keys(SKIN)
    .filter((name) => name !== 'plume')
    .sort((first, second) => SKIN[first] - SKIN[second]),
  'plume',
  'plumeInner',
  'plumeCore',
];

function skinOf({ pattern, ...paint }) {
  const tones = { ...SHARED, ...paint };

  return { pattern, ramps: new Float32Array(ORDER.flatMap((name) => tones[name].flatMap(unit))) };
}

export const AIRCRAFT_SKINS = Object.fromEntries(
  Object.entries(PAINTS).map(([id, paint]) => [id, skinOf(paint)]),
);
