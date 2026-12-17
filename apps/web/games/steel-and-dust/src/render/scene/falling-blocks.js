import { VIEW_WIDTH } from '../../config.js';
import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { blockSize, blockWarning } from '../../sim/hazards/falling-blocks.js';
import { rideColors } from '../ride/ride-colors.js';
import { TILE, drawCell, tileHash } from '../tiles/tile-cells.js';
import { drawBurningWarning, drawFallingGlow } from './falling-glow.js';
import { drawWallBrick, drawWallGap, wallBrickOf } from './wall-brick.js';

const TRICKLE = 5;

const pictureOf = (tiles, name) => {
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
    const y = block.ceiling + ((tick * 2 + i * 23) % Math.max(1, block.floor - block.ceiling));
    painter.alpha(0.6).rect(block.x - 6 + ((i * 5) % 12), Math.round(y), 1, 2);
  }

  painter.alpha(1);
}

// a block that stays is the stone the roots held (seen square once it has landed, its shadow at
// its foot), one that shatters a course of the ceiling: its own picture, or the kit's underside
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
  if (stone && (block.stays || name === art.names.shatter)) {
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

export function blockPicture(block, names) {
  if (!block.stays) {
    return names.shatter;
  }

  return block.state === 'landed' && names.landed ? names.landed : names.block;
}

function drawHanger(context, { block, art }) {
  const open = block.state !== 'hanging' && block.state !== 'warning';
  const hanger = pictureOf(art.tiles, open ? art.names.open : art.names.hanger);
  if (hanger && block.stays) {
    context.drawImage(hanger, Math.round(block.x - hanger.width / 2), block.ceiling);
  }
}

function kitOver(backdrop, mission, block) {
  const zone = mission.zones.find((each) => block.x >= each.left && block.x < each.right);
  const kit = backdrop?.tiles?.kits[zone?.tiles?.kit];

  return kit?.ready ? kit : null;
}

const shown = (block, cameraX) =>
  block.state !== 'gone' && block.x > cameraX - 40 && block.x < cameraX + VIEW_WIDTH + 40;

function drawOne(painter, { block, game, art, kit, colors }) {
  const warning = block.state === 'warning';
  drawHanger(painter.context, { block, art });
  if (warning) {
    drawWarning(painter, { block, colors, tick: game.tickCount });

    const look = { tick: game.tickCount, colors };
    const progress = blockWarning(block);
    drawBurningWarning(painter, { block, fx: art.fx, name: art.names.warn, progress, look });
  }

  const shake = warning ? ((game.tickCount >> 1) & 1) * 2 - 1 : 0;
  drawBlock(painter, { block, art, kit, shake });
  drawFallingGlow(painter.context, { block, fx: art.fx, name: art.names.glow, height: TILE });
}

// a brick of the wall that has come loose leaves its gap, while it falls and after
function drawGapOf(painter, { block, kit, colors, cameraX }) {
  const loose = block.state !== 'hanging' && block.state !== 'warning';
  const inView = loose && block.x > cameraX - 40 && block.x < cameraX + VIEW_WIDTH + 40;
  const brick = inView && wallBrickOf(kit, block);
  if (brick) {
    drawWallGap(painter, brick, colors.shaft);
  }
}

const artOf = (backdrop, colors, theme) => ({
  kitShades: PAINTED_THEMES[theme]?.ground?.kitShades ?? {},
  tiles: backdrop?.tiles,
  fx: backdrop?.zoneScenes?.fx,
  names: backdrop?.fallingBlocks ?? {},
  shadow: colors.wash,
});

// the timber props that hold blocks up: standing with their block on top, or knocked flat
export function drawTimberProps(painter, { game, backdrop, mission, cameraX }) {
  const art = artOf(backdrop, rideColors(mission.theme), mission.theme);
  for (const prop of game.timberProps ?? []) {
    const name = prop.state === 'standing' ? art.names.prop : art.names.propFallen;
    const picture = pictureOf(art.tiles, name);
    if (picture && prop.x > cameraX - 60 && prop.x < cameraX + VIEW_WIDTH + 60) {
      painter.context.drawImage(
        picture,
        Math.round(prop.x - picture.width / 2),
        prop.floor - picture.height,
      );
    }
  }
}

// the blocks the roots hold over the road: hanging, warning, falling, and the ones that stayed
export function drawFallingBlocks(painter, { game, backdrop, mission, cameraX }) {
  const colors = rideColors(mission.theme);
  const art = artOf(backdrop, colors, mission.theme);
  for (const block of game.fallingBlocks ?? []) {
    const kit = kitOver(backdrop, mission, block);
    drawGapOf(painter, { block, kit, colors, cameraX });
    if (shown(block, cameraX)) {
      drawOne(painter, { block, game, art, kit, colors });
    }
  }
}
