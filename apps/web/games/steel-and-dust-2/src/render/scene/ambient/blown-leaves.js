import { VIEW_HEIGHT } from '../../../config.js';
import { LEAF_SHAPES } from '../../../data/leaf-shapes.js';
import { channels, shadeColor } from '../../../lib/color.js';
import { CYCLE_WIDTH, TAU, isOnScreen, scrollX, trait, wrapX } from './motion.js';

const SALT = 7300;
const SIZE = 6;
const FALL_SPAN = VIEW_HEIGHT + SIZE * 2;
// how much darker a leaf is before a wall in the dark
const IN_THE_DARK = -0.34;
const SUN = 1.24;

// a leaf rocks as it falls: it slides to one side, dips, and turns over as it slides back
function leafAt(i, { effect, tick, cameraX }) {
  const seed = i + SALT;
  const beat = tick * (0.022 + trait(seed, 2) * 0.026) + trait(seed, 3) * TAU;
  const slide = Math.sin(beat) * (5 + trait(seed, 4) * 7);
  const dip = Math.cos(beat * 2) * (2 + trait(seed, 1) * 2.5);
  const baseX = trait(seed, 0) * CYCLE_WIDTH + tick * (effect.wind ?? 0) + slide;
  const fall = tick * (0.16 + trait(seed, 6) * 0.24);

  return {
    x: scrollX(baseX, { cameraX, drift: effect.drift }),
    y: wrapX(trait(seed, 5) * FALL_SPAN + fall + dip, FALL_SPAN) - SIZE,
    turn: beat / TAU + trait(seed, 7),
    isMirrored: Math.cos(beat) * (effect.wind ?? 0) < 0,
  };
}

// a dry leaf in the sun is a stronger brown, not a paler one: with white in it, it is a petal or a gem
const inTheSun = (color) => {
  const lit = channels(color).map((value) => Math.min(255, Math.round(value * SUN)));

  return `#${lit.map((value) => value.toString(16).padStart(2, '0')).join('')}`;
};

export const tonesOfLeaf = (color, shade = 0) => ({
  l: shadeColor(inTheSun(color), shade),
  b: shadeColor(color, shade),
  d: shadeColor(shadeColor(color, -0.4), shade),
});

export function drawLeaf(painter, rows, { x, y, tones, isMirrored }) {
  rows.forEach((row, down) => {
    const inks = isMirrored ? [...row].reverse() : [...row];
    inks.forEach((ink, along) => {
      if (tones[ink]) {
        painter.use(tones[ink]).rect(x + along, y + down, 1, 1);
      }
    });
  });
}

// leaves of a few shapes on the wind, each turning over as it goes; before the walls that lie in the dark (`dark`: spans
// in the zone's offsets) they are dark too
export function drawBlownLeaves(painter, { effect, tick, cameraX, colors }) {
  const bright = colors.leaves.map((color) => tonesOfLeaf(color));
  const dim = colors.leaves.map((color) => tonesOfLeaf(color, IN_THE_DARK));
  for (let i = 0; i < effect.count; i++) {
    const leaf = leafAt(i, { effect, tick, cameraX });
    if (isOnScreen(leaf.x, leaf.y, SIZE)) {
      const [x, y] = [Math.round(leaf.x), Math.round(leaf.y)];
      const inDark = (effect.dark ?? []).some(
        ([from, to]) => x + cameraX > from && x + cameraX < to,
      );
      const turns = LEAF_SHAPES[i % LEAF_SHAPES.length];
      const rows = turns[Math.floor(leaf.turn * turns.length * 2) % turns.length];
      const tones = (inDark ? dim : bright)[i % colors.leaves.length];
      drawLeaf(painter, rows, { x, y, tones, isMirrored: leaf.isMirrored });
    }
  }
}
