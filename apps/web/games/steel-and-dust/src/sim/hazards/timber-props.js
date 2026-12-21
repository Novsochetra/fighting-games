import { FX_COLORS } from '../../art/fx-colors.js';
import { overlaps } from '../combat/boxes.js';
import { addDust } from '../fx/particles.js';

// a timber prop is this tall with the block it holds, the block's underside this far over the road,
// and the road either side of it its block strikes as it comes down
const HEIGHT = 55;
const BLOCK_RISE = 40;
const HALF_WIDTH = 10;
const REACH = 36;

export function createTimberProps(props = []) {
  return props.map((prop) => ({ ...prop, state: 'standing' }));
}

export function timberPropBox({ x, floor }) {
  return { x: x - HALF_WIDTH, y: floor - HEIGHT, width: HALF_WIDTH * 2, height: HEIGHT };
}

// one blow knocks a prop out: it falls flat, and the block it held comes down where it stood
export function knockProp(game, prop) {
  prop.state = 'fallen';
  addDust(game, { x: prop.x, y: prop.floor, count: 6, color: FX_COLORS.rootDust });
  game.io.sfx('timber', false, { x: prop.x });

  game.fallingBlocks.push({
    x: prop.x,
    trigger: Infinity,
    stays: false,
    propped: true,
    reach: REACH,
    ceiling: prop.floor - BLOCK_RISE,
    floor: prop.floor,
    state: 'falling',
    time: 0,
    y: prop.floor - BLOCK_RISE,
  });
}

export function timberPropsIn(game, area) {
  return (game.timberProps ?? []).filter(
    (prop) => prop.state === 'standing' && overlaps(area, timberPropBox(prop)),
  );
}
