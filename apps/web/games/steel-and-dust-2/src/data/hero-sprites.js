import { RENDER_SCALE } from '../config.js';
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
  // strips only the hero who names them in `ownStrips` has
  ownFrames: {
    side_kick: 5,
    handstand_kick: 11,
    drop_kick: 6,
    hook_pull: 15,
    hook_kick: 3,
    red_whirl: 12,
    storm_rise: 17,
    diving_hook: 8,
    storm_shade: 5,
    thunder_lance: 8,
    storm_wheel: 10,
    sky_spin: 10,
    falling_thunder: 9,
    staff_whirl: 8,
    thunder_roll: 3,
    thunder_shade: 3,
    iron_stab: 12,
    hammer_rain: 12,
    tiger_rush: 11,
    nunchaku_storm: 11,
    rising_claw: 10,
    comet_kick: 9,
    nunchaku_twirl: 8,
    chain_wheel: 8,
    crescent_kick: 7,
    blue_flame: 7,
    chain_throw: 5,
    chain_catch: 4,
    chain_combo: 7,
    chain_eight: 6,
    chain_lift: 6,
    chain_air: 6,
    chain_slam: 8,
    chain_last: 3,
    violet_arrow: 10,
    viper_ring: 10,
    violet_rise: 11,
    fang_drop: 9,
    cross_cuts: 7,
    moon_cut: 6,
    twin_lunge: 5,
    blade_dance: 11,
    blade_air: 10,
    moon_slide: 11,
    petal_ring: 12,
    rising_blossom: 11,
    falling_petal: 8,
    twin_moons: 7,
    turning_cut: 8,
    low_moon: 6,
    running_cut: 6,
    white_moon: 7,
    blossom_drop: 8,
    low_sweep: 5,
    dav_whirl: 8,
    dav_line: 9,
    dav_storm: 13,
    dav_needles: 10,
    dav_rush: 7,
    dav_wheel: 12,
    dav_roll: 8,
  },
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

export const stripRows = (name, hero) =>
  ONE_ROW_STRIPS.has(name) || hero.keepsWeapon ? 1 : WEAPON_IDS.length;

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
