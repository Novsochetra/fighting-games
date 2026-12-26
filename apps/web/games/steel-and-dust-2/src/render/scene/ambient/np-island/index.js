import { drawDeepLight } from './deep-light.js';
import { drawDuskTree } from './dusk-tree.js';
import { drawFootings } from './footings.js';
import { drawSpring } from './spring.js';
import { drawTakeOff } from './take-off.js';
import { drawWake } from './wake.js';
import { drawWetStone } from './wet-stone.js';

const PARTS = {
  deepLight: drawDeepLight,
  duskTree: drawDuskTree,
  footings: drawFootings,
  spring: drawSpring,
  takeOff: drawTakeOff,
  wake: drawWake,
  wetStone: drawWetStone,
};

export function drawNpIsland(painter, air) {
  PARTS[air.effect.part](painter, air);
}
