import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { hangsAt } from '../../sim/hazards/falling-blocks.js';

export const pictureOf = (tiles, name) => {
  const piece = name && tiles?.dress[name];

  return piece?.ready ? piece.image : null;
};

// one with `frames` of its own plays them (a crate that sways on its rope)
export function pictureNow(tiles, name, tick) {
  const piece = name && tiles?.dress[name];
  const frame = piece?.frames?.length
    ? piece.frames[Math.floor(tick / piece.period) % piece.frames.length]
    : null;

  return frame?.ready ? frame.image : pictureOf(tiles, name);
}

// one with a face of its own (`look`) has pictures of its own, named after the others'
export const lookOf = (name, look) => (look ? `${name}-${look}` : name);

// one let go beside a lamp keeps its light for the first rows of its fall, and one that comes down into a
// beam has none of it on the way (`blockLit`: [up to how many rows down, its picture], the nearest first)
function stoneThatStays(block, { block: name, blockLit = [] }) {
  if (block.state === 'landed') {
    return name;
  }

  const fallen = block.y - hangsAt(block);
  const [, lit] = blockLit.find(([rows]) => fallen <= rows) ?? [];

  return lit ?? name;
}

export function blockPicture(block, names) {
  if (block.propped) {
    const stone = (block.state === 'rested' && names.propStoneWet) || names.propStone;

    return lookOf(stone, block.look);
  }

  return block.stays ? stoneThatStays(block, names) : (block.stone ?? names.shatter);
}

// what a road's loose blocks and the props under them are drawn from
export const artOf = (backdrop, colors, theme) => ({
  kitShades: PAINTED_THEMES[theme]?.ground?.kitShades ?? {},
  tiles: backdrop?.tiles,
  fx: backdrop?.zoneScenes?.fx,
  names: backdrop?.fallingBlocks ?? {},
  shadow: colors.blockShade ?? colors.wash,
  closeShade: Boolean(colors.blockShade),
});
