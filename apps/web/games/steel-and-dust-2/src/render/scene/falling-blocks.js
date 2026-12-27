import { VIEW_WIDTH } from '../../config.js';
import { POOL_LEVEL, isUnderShallows } from '../../data/missions/moats.js';
import { blockSize, blockWarning, stepOf } from '../../sim/hazards/falling-blocks.js';
import { rideColors } from '../ride/ride-colors.js';
import { TILE, drawCell, tileHash } from '../tiles/tile-cells.js';
import { artOf, blockPicture, pictureNow, pictureOf } from './block-art.js';
import { drawLooseWarning } from './breaking/loose-warning.js';
import { drawCollapse } from './collapse-dust.js';
import { drawBurningWarning, drawFallingGlow } from './falling-glow.js';
import { drawOnWall, isLoose, scarOf, seamOf } from './loose-lump.js';
import { drawWaterOver } from './pool-water.js';
import { drawWallBrick, holeOf, wallBrickOf } from './wall-brick.js';

const TRICKLE = 5;

const SHADE = { from: -2, high: 2, faint: 0.2, gains: 0.4 };
// a road with a shade of its own (`blockShade`) stands before a dark wall: over the floor's edge nobody would see the
// shade, so it takes the light off that edge
const SHADE_ON_EDGE = { from: 0, high: 4, faint: 0.5, gains: 0.4 };

// dust trickles from where the block hangs, and its shadow gathers on the floor under it
function drawWarning(painter, { block, colors, tick }) {
  const progress = blockWarning(block);
  const half = Math.round(4 + progress * 12);
  const shade = colors.blockShade ? SHADE_ON_EDGE : SHADE;
  painter
    .alpha(shade.faint + shade.gains * progress)
    .use(colors.blockShade ?? colors.wash)
    .rect(block.x - half, block.floor + shade.from, half * 2, shade.high);

  painter.use(colors.dust);
  for (let i = 0; i < TRICKLE; i++) {
    const y = block.y + ((tick * 2 + i * 23) % Math.max(1, block.floor - block.y));
    painter.alpha(0.6).rect(block.x - 6 + ((i * 5) % 12), Math.round(y), 1, 2);
  }

  painter.alpha(1);
}

// on a road with a shade of its own for it (`blockShade`) it is no wider than the block
export function shadowOf(block, { closeShade }) {
  const out = closeShade ? 0 : 2;
  const width = Math.min(blockSize(block), stepOf(block)[0]) + 2 * out;

  return { left: block.x - width / 2, width };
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
    const { left, width } = shadowOf(block, art);
    painter
      .alpha(0.45)
      .use(art.shadow)
      .rect(left, block.floor - 1, width, 2);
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

// the root that holds a block that stays is painted with its stone in its grip, and without it once it
// has let go; one a prop held never hung
const hangerOf = (block, art, tick) =>
  block.stays && !block.propped
    ? pictureNow(art.tiles, isLoose(block) ? art.names.open : art.names.hanger, tick)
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
  const hanger = hangerOf(block, art, game.tickCount);
  if (hanger) {
    const left = Math.round(block.x - hanger.width / 2) + shake;
    painter.context.drawImage(hanger, left, block.ceiling);
  }

  if (block.warn && block.state !== 'hanging') {
    drawLooseWarning(painter.context, { block, terrain: game.terrain });
  } else if (warning) {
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

// a block a prop held, at rest in a pool, stands in its water as everything else there does, and is seen in it
function wetFoot(painter, { block, mission, art, cameraX, tick }) {
  const picture = pictureOf(art.tiles, blockPicture(block, art.names));
  if (block.state !== 'rested' || !picture || !isUnderShallows(mission, block)) {
    return;
  }

  const from = Math.round(block.x - picture.width / 2);
  const foot = { from, to: from + picture.width, floor: block.floor };
  drawWaterOver(painter, foot, { theme: mission.theme, cameraX, tick });

  const shown = pictureNow(art.tiles, art.names.propStoneShown, tick);
  if (shown) {
    painter.context.drawImage(shown, Math.round(block.x - shown.width / 2), POOL_LEVEL + 1);
  }
}

export function wallHoles({ game, backdrop, mission }) {
  return (game?.fallingBlocks ?? [])
    .filter(isLoose)
    .map((block) => wallBrickOf(kitOver(backdrop, mission, block), block))
    .filter(Boolean)
    .map(holeOf);
}

// the blocks the roots hold over the road: hanging, warning, falling, and the ones that stayed
export function drawFallingBlocks(painter, { game, backdrop, mission, cameraX }) {
  const colors = rideColors(mission.theme);
  const art = artOf(backdrop, colors, mission.theme);
  for (const block of (game.fallingBlocks ?? []).filter((each) => inView(each, cameraX))) {
    drawOnWall(painter.context, pictureOf(art.tiles, scarOf(block, art.names)), { block });
    if (block.state !== 'gone') {
      const kit = kitOver(backdrop, mission, block);
      drawOne(painter, { block, game, art, kit, colors });
      wetFoot(painter, { block, mission, art, cameraX, tick: game.tickCount });
    }

    drawCollapse(painter, { block, game, fx: art.fx, colors });
  }
}
