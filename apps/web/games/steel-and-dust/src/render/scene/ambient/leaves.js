import { VIEW_HEIGHT } from '../../../config.js';
import { shadeColor } from '../../../lib/color.js';
import { CYCLE_WIDTH, TAU, isOnScreen, scrollX, trait, twoFrame, wrapX } from './motion.js';

const SALT = 7000;
const FALL_SPAN = VIEW_HEIGHT + 8;

function leafAt(i, { effect, tick, cameraX }) {
  const seed = i + SALT;
  const fall = 0.25 + trait(seed, 1) * 0.35;
  const swayRate = 0.02 + trait(seed, 2) * 0.03;
  const sway = Math.sin(tick * swayRate + trait(seed, 3) * TAU) * (2 + trait(seed, 4) * 4);
  const baseX = trait(seed, 0) * CYCLE_WIDTH + tick * (effect.wind ?? 0) + sway;

  return {
    x: scrollX(baseX, { cameraX, drift: effect.drift }),
    y: wrapX(trait(seed, 5) * FALL_SPAN + tick * fall, FALL_SPAN) - 4,
    frame: twoFrame(tick + seed * 3, 7 + Math.floor(trait(seed, 6) * 8)),
  };
}

// a leaf turns as it falls, a fleck of two by one; a road with bigger leaves (`fleck`) turns
// three by two
function drawLeaf(painter, leaf, { shade, fleck }) {
  const [long, short] = fleck ? [3, 2] : [2, 1];
  const [width, height] = leaf.frame ? [short, long] : [long, short];
  painter.use(shade.body).rect(leaf.x, leaf.y, width, height);
  painter.use(shade.light).rect(leaf.x, leaf.y, 1, 1);
}

export function drawLeaves(painter, { effect, tick, cameraX, colors }) {
  const shades = colors.leaves.map((color) => ({ body: color, light: shadeColor(color, 0.35) }));
  for (let i = 0; i < effect.count; i++) {
    const leaf = leafAt(i, { effect, tick, cameraX });
    if (isOnScreen(leaf.x, leaf.y, 2)) {
      drawLeaf(painter, leaf, { shade: shades[i % shades.length], fleck: effect.fleck });
    }
  }
}
