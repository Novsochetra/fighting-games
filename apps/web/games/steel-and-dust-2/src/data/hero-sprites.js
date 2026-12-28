import { RENDER_SCALE } from '../config.js';
import { HERO_OWN_FRAMES } from './hero-own-frames.js';
import { WEAPON_IDS } from './weapons/index.js';

export const HERO_SPRITES = {
  frameWidth: 128,
  frameHeight: 80,
  feetY: 76,
  scale: 1 / RENDER_SCALE,
  frames: {
    idle: 6,
    walk: 8,
    run: 8,
    jump: 8,
    land: 4,
    dash: 4,
    hurt: 4,
    juggle: 4,
    down: 4,
    getup: 5,
    ko: 4,
    win: 4,
    slash1: 5,
    slash2: 5,
    spin_slash: 6,
    thrust: 6,
    rising_dragon: 6,
    cleave: 8,
    air_slash: 4,
    air_rising_cut: 4,
    meteor_slash: 4,
    plunge: 4,
    ult: 9,
  },
  ownFrames: HERO_OWN_FRAMES,
};

// an ultimate's strips have a single row: every Shade calls up its own blade for it, whatever it holds
export const ONE_ROW_STRIPS = new Set(['ult']);

// a hero whose ultimate is drawn from its other strips (Bokator, bare-handed) has none of its own
export function stripsOf(hero) {
  const shared = Object.keys(HERO_SPRITES.frames).filter(
    (name) => !ONE_ROW_STRIPS.has(name) || hero.ultStrip,
  );

  return [...shared, ...(hero.ownStrips ?? [])];
}

export const frameCount = (name) => HERO_SPRITES.frames[name] ?? HERO_SPRITES.ownFrames[name];

// a hero's feet stand in the middle of his frame, however wide it is
export const frameWidthOf = (hero) => hero.frameWidth ?? HERO_SPRITES.frameWidth;

// px from his feet to the bottom of his frame, however tall it is
export const footRoomOf = (hero) => hero.footRoom ?? HERO_SPRITES.frameHeight - HERO_SPRITES.feetY;

const hasOneRow = (name, hero) =>
  ONE_ROW_STRIPS.has(name) || hero.keepsWeapon || hero.ownStrips?.includes(name);

// a strip only one hero has shows him with his own weapon, whatever else he may take up
export const stripRows = (name, hero) => (hasOneRow(name, hero) ? 1 : WEAPON_IDS.length);

// the grid strip the art is drawn in, which the hero select shows
export function stripPath(hero, name) {
  return name === 'ult' ? hero.ultStrip : `${hero.directory}hero_${name}.png`;
}

// the strip cut down to its painted pieces (tools/pack_hero_strips.py), which the game draws from
export function packedStripPath(hero, name) {
  return stripPath(hero, name).replace(/[^/]+$/, 'packed/$&');
}

// move id -> [strip, strike frame]; a move's own `sprite` wins over this table
export const HERO_MOVE_SPRITES = {
  L1: ['slash1', 2],
  L2: ['slash2', 3],
  L3: ['spin_slash', 3],
  L4: ['thrust', 3],
  LLK: ['rising_dragon', 2],
  UK: ['rising_dragon', 2],
  K1: ['cleave', 3],
  AL: ['air_slash', 2],
  AL2: ['air_rising_cut', 2],
  AK: ['meteor_slash', 3],
  ADK: ['plunge', 2],
};

export const ULT_SPRITES = [
  ['slash1', 2],
  ['slash2', 3],
  ['spin_slash', 3],
  ['thrust', 3],
];
