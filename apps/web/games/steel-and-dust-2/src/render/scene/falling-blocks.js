import { VIEW_WIDTH } from '../../config.js';
import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { blockSize, blockWarning, hangsAt } from '../../sim/hazards/falling-blocks.js';
import { rideColors } from '../ride/ride-colors.js';
import { TILE, drawCell, tileHash } from '../tiles/tile-cells.js';
import { drawCollapse } from './collapse-dust.js';
import { drawBurningWarning, drawFallingGlow } from './falling-glow.js';
import { drawOnWall, isLoose, scarOf, seamOf } from './loose-lump.js';
import { drawWallBrick, holeOf, wallBrickOf } from './wall-brick.js';

const TRICKLE = 5;

export const pictureOf = (tiles, name) => {
  const piece = name && tiles?.dress[name];

  return piece?.ready ? piece.image : null;
};

// dust trickles from where the block hangs, and its shadow gathers on the floor under it
function drawWarning(painter, { block, colors, tick }) {
  const progress = blockWarning(block);
  const half = Math.round(4 + progress * 12);
  painter
    .alpha(0.2 + 0.4 * progress)
    .use(colors.wash)
    .rect(block.x - half, block.floor - 2, half * 2, 2);

  painter.use(colors.dust);
  for (let i = 0; i < TRICKLE; i++) {
    const y = block.y + ((tick * 2 + i * 23) % Math.max(1, block.floor - block.y));
    painter.alpha(0.6).rect(block.x - 6 + ((i * 5) % 12), Math.round(y), 1, 2);
  }

  painter.alpha(1);
}

// a block that stays is the stone the roots held (its shadow at its foot once it has landed), one
// that shatters a course of the ceiling: its own picture, or the kit's underside
function drawBlock(painter, { block, art, kit, shake }) {
  const brick = wallBrickOf(kit, block, art.kitShades);
  if (brick) {
    drawWallBrick(painter.context, brick, { dx: shake, dy: Math.round(block.y - block.ceiling) });

    return;
  }

  const size = blockSize(block);
  if (block.state === 'landed') {
    painter
      .alpha(0.45)
      .use(art.shadow)
      .rect(block.x - size / 2 - 2, block.floor - 1, size + 4, 2);
    painter.alpha(1);
  }

  const { context } = painter;
  const name = blockPicture(block, art.names);
  const stone = pictureOf(art.tiles, name) ?? pictureOf(art.tiles, art.names.block);
  if (stone) {
    context.drawImage(
      stone,
      Math.round(block.x - stone.width / 2) + shake,
      Math.round(block.y - stone.height),
    );
  } else if (kit) {
    const y = Math.round(block.y - size);
    drawCell(context, kit.image, {
      piece: 'under',
      seed: tileHash(block.x, 0),
      x: block.x - TILE / 2 + shake,
      y,
    });
  }
}

// one let go beside a lamp keeps its light for the first rows of its fall (`blockLit`: [up to how many
// rows down, its picture], the nearest first)
function stoneThatStays(block, { block: name, blockLit = [] }) {
  const [, lit] = blockLit.find(([rows]) => block.y - hangsAt(block) <= rows) ?? [];

  return lit ?? name;
}

// one with a face of its own (`look`) has pictures of its own, named after the others'
export const lookOf = (name, look) => (look ? `${name}-${look}` : name);

export function blockPicture(block, names) {
  if (block.propped) {
    return lookOf(names.propStone, block.look);
  }

  return block.stays ? stoneThatStays(block, names) : (block.stone ?? names.shatter);
}

// the root that holds a block that stays is painted with its stone in its grip, and without it once it
// has let go; one a prop held never hung
const hangerOf = (block, art) =>
  block.stays && !block.propped
    ? pictureOf(art.tiles, isLoose(block) ? art.names.open : art.names.hanger)
    : null;

function kitOver(backdrop, mission, block) {
  const zone = mission.zones.find((each) => block.x >= each.left && block.x < each.right);
  const kit = backdrop?.tiles?.kits[zone?.tiles?.kit];

  return kit?.ready ? kit : null;
}

// one that comes down in crumbs rolls its dust onto the screen from further off
function inView(block, cameraX) {
  const margin = block.crumbs ? 90 : 40;

  return block.x > cameraX - margin && block.x < cameraX + VIEW_WIDTH + margin;
}

function drawOne(painter, { block, game, art, kit, colors }) {
  const warning = block.state === 'warning';
  const shake = warning ? ((game.tickCount >> 1) & 1) * 2 - 1 : 0;
  const hanger = hangerOf(block, art);
  if (hanger) {
    const left = Math.round(block.x - hanger.width / 2) + shake;
    painter.context.drawImage(hanger, left, block.ceiling);
  }

  if (warning) {
    drawWarning(painter, { block, colors, tick: game.tickCount });

    const look = { tick: game.tickCount, colors };
    const progress = blockWarning(block);
    drawBurningWarning(painter, { block, fx: art.fx, name: art.names.warn, progress, look });
  }

  const seam = pictureOf(art.tiles, seamOf(block, art.names));
  drawOnWall(painter.context, seam, { block, shake });
  if (!seam && (!hanger || isLoose(block))) {
    drawBlock(painter, { block, art, kit, shake });
  }

  drawFallingGlow(painter.context, { block, fx: art.fx, name: art.names.glow, height: TILE });
}

export function wallHoles({ game, backdrop, mission }) {
  return (game?.fallingBlocks ?? [])
    .filter(isLoose)
    .map((block) => wallBrickOf(kitOver(backdrop, mission, block), block))
    .filter(Boolean)
    .map(holeOf);
}

export const artOf = (backdrop, colors, theme) => ({
  kitShades: PAINTED_THEMES[theme]?.ground?.kitShades ?? {},
  tiles: backdrop?.tiles,
  fx: backdrop?.zoneScenes?.fx,
  names: backdrop?.fallingBlocks ?? {},
  shadow: colors.wash,
});

// the blocks the roots hold over the road: hanging, warning, falling, and the ones that stayed
export function drawFallingBlocks(painter, { game, backdrop, mission, cameraX }) {
  const colors = rideColors(mission.theme);
  const art = artOf(backdrop, colors, mission.theme);
  for (const block of (game.fallingBlocks ?? []).filter((each) => inView(each, cameraX))) {
    drawOnWall(painter.context, pictureOf(art.tiles, scarOf(block, art.names)), { block });
    if (block.state !== 'gone') {
      const kit = kitOver(backdrop, mission, block);
      drawOne(painter, { block, game, art, kit, colors });
    }

    drawCollapse(painter, { block, game, fx: art.fx, colors });
  }
}
