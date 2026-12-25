import { GEM_HUES, GLOW_HUES, ICE_HUES, LAVA_HUE } from '../../art/cave-colors.js';
import { clamp } from '../../sim/core.js';

const FROZEN = 262;
const SCORCHED = 370;

const NAMES = {
  ice: 'Ice cave',
  lava: 'Lava cave',
  glow: 'Glowing cave',
  crystal: 'Crystal cave',
};

export const caveName = ({ kind }) => NAMES[kind];

export function themeOf(planet, random) {
  const { T: warmth, volc = 0, stage = 0, water } = planet;
  const roll = random.next();

  if (warmth < FROZEN) {
    return { kind: 'ice', hue: ICE_HUES.from + ICE_HUES.spread * roll, hasPool: false };
  }

  if (warmth > SCORCHED || volc > 0.75 + 0.5 * roll) {
    return { kind: 'lava', hue: LAVA_HUE, hasPool: true };
  }

  const hue = random.pick(GEM_HUES) + random.range(-0.015, 0.015);
  const isAlive = stage >= 3 && roll < 0.62;

  return {
    kind: isAlive ? 'glow' : 'crystal',
    hue: isAlive ? GLOW_HUES.from + GLOW_HUES.spread * clamp(roll / 0.62) : hue,
    hasPool: water > 0.05,
  };
}
