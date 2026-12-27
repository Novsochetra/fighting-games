import { drawStrewn } from '../ride/stone-strikes.js';
import { drawBroken } from './breaking/index.js';
import { drawCrumbles } from './crumbles.js';
import { drawFallingBlocks } from './falling-blocks.js';
import { drawTimberProps } from './timber-props.js';

// the blocks that fall go last, over the rest
export function drawLooseStones(painter, scene) {
  drawStrewn(painter, scene);
  drawBroken(painter, scene);
  drawTimberProps(painter, scene);
  drawCrumbles(painter, scene);
  drawFallingBlocks(painter, scene);
}
