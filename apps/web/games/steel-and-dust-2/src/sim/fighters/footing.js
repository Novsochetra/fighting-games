import { lineUpAtEdge } from './edge-line.js';
import { settleBodies } from './lying.js';
import { keepFeetOnFloor } from './stride.js';

// where everyone stands and lies once a tick has moved them all
export function settleFooting(game) {
  lineUpAtEdge(game);
  keepFeetOnFloor(game);
  settleBodies(game);
}
