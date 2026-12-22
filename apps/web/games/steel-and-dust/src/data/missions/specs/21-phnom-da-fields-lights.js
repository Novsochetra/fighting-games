import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(4);

// each warm light: where its flame burns (x, row) and the floor its pool lies on
const EMBERS = { x: at(11) + 6, row: 122, floor: 136 };
const KEEPERS = { x: at(44) + 12, row: 132, floor: 141 };
const FIRE = { x: at(61) + 12, row: 108, floor: 120 };

// the soft discs round a flame, by half their height, and the light it throws on its floor
const DAMP = 'dress/fields-halo';
const LIT = 'dress/fields-halo-lamp';
const GLARE = 'dress/fields-halo-small';
const BLAZE = 'dress/fields-halo-fire';
const HALVES = { [DAMP]: 27, [LIT]: 22, [GLARE]: 12, [BLAZE]: 47 };
const halo = (name, { x, row }, alpha) => ({ name, x, y: row - HALVES[name], alpha, flicker: 0.2 });
const pool = (name, { x, floor }, alpha) => ({ name, x, y: floor - 7, alpha });
const moved = (spot, dx, dy) => ({ ...spot, x: spot.x + dx, row: spot.row + dy });

const LIGHTS = {
  kind: 'lightSprites',
  plane: 'road',
  lights: [
    // the watchman's bowl of embers, its pool on the grass out to both legs of his stage
    halo(DAMP, EMBERS, 0.8),
    pool('pool-lamp', moved(EMBERS, -8, 0), 0.6),
    pool('pool-lamp', moved(EMBERS, 12, 0), 0.6),
    // the keeper's lamp in its hole: its stones, the dark wall round it and the steps under it
    halo(LIT, KEEPERS, 0.75),
    halo(GLARE, KEEPERS, 0.4),
    pool('pool-lamp', KEEPERS, 0.5),
    pool('pool-lamp', { ...KEEPERS, floor: 152 }, 0.45),
    // the fire, the tarp's underside over it and the sandbags' near side
    halo(BLAZE, FIRE, 0.62),
    halo(DAMP, moved(FIRE, 0, 4), 0.5),
    halo(BLAZE, moved(FIRE, 2, -18), 0.34),
    pool('pool-fire', FIRE, 0.85),
  ],
};

const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

// the levee's hollow has the open water's light alone: the pale sky thrown up on its clay (`bounce_pieces`
// in pd_zone_fields_bounce.py), four pictures on one spot that fade into each other
const BOUNCE = {
  kind: 'lightSprites',
  plane: 'road',
  lights: four('dress/fields-bounce').map((name) => ({
    name,
    x: 936,
    y: 122,
    alpha: 0.8,
    pulse: 140,
  })),
};

// what the three flames throw on the things about them, edge by edge (`LAMPS` in
// pd_zone_fields_glow.py): the picture's middle and its first row
const LIT_THINGS = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: four('dress/fields-glow-stage'), x: 186, y: 41, period: 8 },
    { frames: four('dress/fields-glow-niche'), x: 720, y: 67, period: 9, phase: 5 },
    { frames: four('dress/fields-glow-fire'), x: 992, y: 14, period: 6, phase: 2 },
  ],
};

// the three lamps on the spirit house's shelf (`WICKS` in pd_zone_fields_offering.py), as far off as
// the bank it stands on
const SHELF = { parallax: 0.45, plane: 'back' };
const OFFERED = [94, 100, 106];
const WICKS = {
  kind: 'loops',
  plane: SHELF.plane,
  loops: OFFERED.map((x, i) => ({
    frames: four('dress/fields-wick'),
    x,
    foot: 154,
    period: 4 + i,
    phase: i * 3,
    parallax: SHELF.parallax,
  })),
};
const SHELF_LIGHT = {
  kind: 'lightSprites',
  plane: SHELF.plane,
  lights: OFFERED.map((x) => ({
    ...halo(GLARE, { x, row: 151 }, 0.6),
    parallax: SHELF.parallax,
  })),
};

const FIRE_BEATS = [0, 1, 2, 3, 4, 5, 6, 7].map((beat) => `dress/fields-fire-${beat}`);

const FLAMES = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: FIRE_BEATS, x: FIRE.x, foot: FIRE.floor - 4, period: 5 },
    { frames: four('ember'), x: FIRE.x + 4, foot: FIRE.floor - 24, period: 7 },
    { frames: four('dress/fields-lamp-flame'), x: KEEPERS.x, foot: 136, period: 5 },
  ],
};

// sparks off the fire, and its smoke drifting right under the tarp's edge
const SPARKS = { kind: 'embers', plane: 'road', drift: 1, emitters: [{ x: FIRE.x, y: FIRE.row }] };
const SMOKE = { kind: 'smoke', plane: 'road', drift: 1, emitters: [{ x: FIRE.x + 6, y: 96 }] };

export const FIELDS_FIRE_PICTURES = [
  ...Object.keys(HALVES),
  ...BOUNCE.lights.map(({ name }) => name),
  ...[...WICKS.loops, ...FLAMES.loops, ...LIT_THINGS.loops].flatMap(({ frames }) => frames),
];

export const FIELDS_LIGHTS = [
  WICKS,
  SHELF_LIGHT,
  LIT_THINGS,
  FLAMES,
  SPARKS,
  SMOKE,
  BOUNCE,
  LIGHTS,
];
