import { DERRICK_ROPE, PLAIN_BLOCK } from '../../art/derrick-colors.js';
import { BODY_ART } from '../../art/weapon-art.js';
import { VIEW_WIDTH } from '../../config.js';
import { DERRICK } from '../../data/derricks.js';
import { blockAt } from '../../sim/hazards/derrick-swing.js';
import { floorBelow } from '../../sim/stage/terrain.js';
import { drawFx } from './ambient/fx-sprite.js';

const MARGIN = 40;
const STRAND = 2;

const inView = ({ x, reach }, cameraX) =>
  x + reach > cameraX - MARGIN && x - reach < cameraX + VIEW_WIDTH + MARGIN;

// while it waits it turns a little on its rope: how far to each side, and how slowly; and how many ticks
// it takes to begin again once its swing has died away
const IDLE = { reach: 2.4, pace: 46, begin: 200 };

// one with a `sway` goes on turning as it is let down, and turns again once it has been wound up
const STIR = {
  still: () => 1,
  loosed: ({ sway, time }) => (sway ? 1 - time / DERRICK.loosed : 0),
  hung: ({ sway, time }) => (sway ? Math.min(1, time / IDLE.begin) : 0),
};

const stirOf = (derrick) => (derrick.sway ?? IDLE.reach) * (STIR[derrick.state]?.(derrick) ?? 0);

// the block as it hangs on this tick: it stirs while it waits, and shakes on its tightened rope before
// it is let go
export function hangingBlock(derrick, tick = 0) {
  const block = blockAt(derrick);
  const shudder = derrick.state === 'loosed' ? ((derrick.time >> 1) & 1) * 2 - 1 : 0;
  const stir = stirOf(derrick) * Math.sin(tick / IDLE.pace);

  return { x: Math.round(block.x + stir) + shudder, y: Math.round(block.y) };
}

export const shadowShare = (floor, y) => Math.max(0, 1 - Math.max(0, floor - y) / DERRICK.shadow);

function drawShadow(painter, derrick, { terrain, tickCount }) {
  const { x, y } = hangingBlock(derrick, tickCount);
  const floor = floorBelow(terrain, x, y);
  const share = shadowShare(floor, y);
  const half = Math.round(4 + DERRICK.halfWidth * share);

  painter.use(BODY_ART.shadow).alpha(0.18 + 0.22 * share);
  painter.rect(x - half, floor, half * 2, 2);
  painter.rect(x - half + 3, floor + 2, half * 2 - 6, 1).alpha(1);
}

export function drawDerrickShadows(painter, { game, cameraX }) {
  for (const derrick of game.derricks.filter((each) => inView(each, cameraX))) {
    drawShadow(painter, derrick, game);
  }
}

// a taut rope: its shaded edge, and two strands whose light changes sides as they wind
function drawRope(painter, from, to) {
  const rows = to.y - from.y;
  for (let row = 0; row < rows; row += STRAND) {
    const x = Math.round(from.x + ((to.x - from.x) * row) / rows);
    const height = Math.min(STRAND, rows - row);
    const isNear = (row / STRAND) % 2;

    painter.use(DERRICK_ROPE.edge).rect(x + 1, from.y + row, 1, height);
    painter.use(DERRICK_ROPE.body).rect(x - 1, from.y + row, 2, height);
    painter.use(DERRICK_ROPE.light).rect(x - isNear, from.y + row, 1, height - 1);
  }
}

function drawBand(painter, x, top) {
  painter.use(DERRICK_ROPE.edge).rect(x - 1, top - 1, 4, DERRICK.height + 2);
  painter.use(DERRICK_ROPE.body).rect(x, top - 1, 2, DERRICK.height + 1);
  for (let row = 0; row < DERRICK.height; row += 3) {
    painter.use(DERRICK_ROPE.light).rect(x + (row % 2), top + row, 1, 1);
  }
}

// the block in code, until its picture is in: squared stone in a sling
function drawPlainBlock(painter, { x, y }) {
  const { halfWidth, height, sling } = DERRICK;
  const [left, top, width] = [x - halfWidth, y - height, halfWidth * 2];
  const bands = [left + 5, left + width - 7];

  painter.use(DERRICK_ROPE.body);
  bands.forEach((band) => painter.line({ x, y: top - sling }, { x: band, y: top - 1 }, 2));
  painter.use(PLAIN_BLOCK.joint).rect(left, top, width, height);
  painter.use(PLAIN_BLOCK.shade).rect(left + 1, top + 1, width - 2, height - 2);
  painter.use(PLAIN_BLOCK.face).rect(left + 1, top + 1, width - 4, height - 5);
  painter.use(PLAIN_BLOCK.lit).rect(left + 1, top + 1, width - 3, 2);
  painter.rect(left + 1, top + 1, 1, height - 6);
  painter
    .use(PLAIN_BLOCK.moss)
    .rect(left + 10, top, 7, 2)
    .rect(left + 2, top + height - 4, 4, 2);
  bands.forEach((band) => drawBand(painter, band, top));
}

// [ticks after its turn, how far from its middle] of the dust its ropes grind off it at each end of its sway
const GRIT = [
  [0, -7],
  [5, 6],
  [9, -3],
  [16, 9],
  [22, 1],
];
const GRIT_FALL = { ticks: 34, pull: 0.05 };

function drawGrit(painter, { x, y }, tick) {
  const turned = ((tick / IDLE.pace + Math.PI / 2) % Math.PI) * IDLE.pace;

  painter.use(PLAIN_BLOCK.lit);
  for (const [after, across] of GRIT) {
    const time = turned - after;
    if (time > 0 && time < GRIT_FALL.ticks) {
      painter.alpha(1 - time / GRIT_FALL.ticks);
      painter.rect(x + across, Math.round(y + GRIT_FALL.pull * time * time), 1, 2);
    }
  }

  painter.alpha(1);
}

function drawBlock(painter, derrick, { sprites, tick }) {
  const { x, y } = hangingBlock(derrick, tick);
  if (derrick.sway && stirOf(derrick) === derrick.sway) {
    drawGrit(painter, { x, y }, tick);
  }

  const { art } = derrick;
  const image = sprites?.[art]?.ready ? sprites[art].image : null;
  const top = y - (image?.height ?? DERRICK.height + DERRICK.sling);

  drawRope(painter, { x: derrick.x, y: derrick.y }, { x, y: top });
  if (image) {
    drawFx(painter, sprites, art, { x: x - (image.width >> 1), y: top, blend: 'source-over' });
  } else {
    drawPlainBlock(painter, { x, y });
  }
}

export function drawDerricks(painter, { game, sprites, cameraX }) {
  for (const derrick of game.derricks.filter((each) => inView(each, cameraX))) {
    drawBlock(painter, derrick, { sprites, tick: game.tickCount });
  }
}
