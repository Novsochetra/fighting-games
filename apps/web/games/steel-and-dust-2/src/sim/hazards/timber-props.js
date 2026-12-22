import { FX_COLORS } from '../../art/fx-colors.js';
import { overlaps } from '../combat/boxes.js';
import { addDust } from '../fx/particles.js';

// a timber prop is this tall with the block it holds, the block's underside this far over the road,
// and the road either side of it its block strikes as it comes down
const HEIGHT = 55;
const BLOCK_RISE = 40;
const HALF_WIDTH = 10;
const REACH = 36;

// one that `warns` leans this long under its block before it lets go
export const PROP_WARN = 36;

export function createTimberProps(props = []) {
  return props.map((prop) => ({ ...prop, state: 'standing' }));
}

export const propTop = ({ floor }) => floor - BLOCK_RISE;

export const propWarning = (prop) => (prop.state === 'giving' ? prop.time / PROP_WARN : 0);

export function timberPropBox({ x, floor }) {
  return { x: x - HALF_WIDTH, y: floor - HEIGHT, width: HALF_WIDTH * 2, height: HEIGHT };
}

// a block with a size of its own strikes no wider than it is
export const propReach = ({ size }) => (size ? size[0] / 2 : REACH);

function letGo(game, prop) {
  prop.state = 'fallen';
  addDust(game, { x: prop.x, y: prop.floor, count: 6, color: FX_COLORS.rootDust });
  game.io.sfx('timber', false, { x: prop.x });

  game.fallingBlocks.push({
    x: prop.x,
    trigger: Infinity,
    stays: prop.stays ?? false,
    ...(prop.size && { size: prop.size }),
    ...(prop.look && { look: prop.look }),
    ...(prop.crumbs && { crumbs: true }),
    propped: true,
    reach: propReach(prop),
    ceiling: propTop(prop),
    floor: prop.floor,
    state: 'falling',
    time: 0,
    y: propTop(prop),
  });
}

// one blow is enough for a prop, though one that `warns` gives everybody time to get out first
export function knockProp(game, prop) {
  if (!prop.warns) {
    letGo(game, prop);

    return;
  }

  Object.assign(prop, { state: 'giving', time: 0 });
  addDust(game, { x: prop.x, y: propTop(prop), count: 4, color: FX_COLORS.rootDust });
  game.io.sfx('creak', false, { x: prop.x });
}

export function updateTimberProps(game) {
  for (const prop of game.timberProps ?? []) {
    if (prop.state === 'giving' && ++prop.time >= PROP_WARN) {
      letGo(game, prop);
    }
  }
}

export function timberPropsIn(game, area) {
  return (game.timberProps ?? []).filter(
    (prop) => prop.state === 'standing' && overlaps(area, timberPropBox(prop)),
  );
}
