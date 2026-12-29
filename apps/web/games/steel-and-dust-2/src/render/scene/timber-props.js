import { VIEW_WIDTH } from '../../config.js';
import { propReach, propTop, propWarning } from '../../sim/hazards/timber-props.js';
import { rideColors } from '../ride/ride-colors.js';
import { artOf, lookOf, pictureNow } from './block-art.js';
import { drawDangerMark } from './danger-mark.js';

const MARGIN = 60;

// a giving prop is laid in this many bands from its top to its foot, each a pixel further over than
// the one under it, so it leans on its foot and no pixel of it is turned
const BANDS = 3;

const DUST_SPACING = 4;

const jolt = ({ tickCount }) => (tickCount >> 2) & 1;

function drawLeaning(context, picture, { left, top, lean }) {
  const height = Math.ceil(picture.height / BANDS);
  for (let i = 0; i < BANDS; i++) {
    const from = i * height;
    const tall = Math.min(height, picture.height - from);
    const over = Math.round((lean * (BANDS - 1 - i)) / (BANDS - 1));
    const place = [left + over, top + from, picture.width, tall];
    context.drawImage(picture, 0, from, picture.width, tall, ...place);
  }
}

function drawDust(painter, { prop, color, tick }) {
  const top = propTop(prop);
  const half = propReach(prop);
  painter.use(color).alpha(0.8);
  for (let i = 0; i * DUST_SPACING < half * 2; i++) {
    const y = top + ((tick * 2 + i * 23) % (prop.floor - top - 2));
    painter.rect(prop.x - half + i * DUST_SPACING + (i % 2), y, 1, 2);
  }

  painter.alpha(1);
}

function dangerOf(prop, blocks = []) {
  if (prop.state === 'giving') {
    return 0.6 + 0.4 * propWarning(prop);
  }

  const falling = ({ x, state }) => x === prop.x && state === 'falling';

  return prop.warns && blocks.some(falling) ? 1 : 0;
}

function drawDanger(painter, { prop, game }) {
  const strength = dangerOf(prop, game.fallingBlocks);
  if (strength) {
    const half = propReach(prop);
    const lit = jolt(game);
    drawDangerMark(painter, { x: prop.x - half, y: prop.floor, width: half * 2, strength, lit });
  }
}

function drawGiving(painter, { prop, picture, spot, game, color }) {
  const lean = (propWarning(prop) < 0.5 ? 1 : 2) - jolt(game);
  drawLeaning(painter.context, picture, { ...spot, lean });
  drawDust(painter, { prop, color, tick: game.tickCount });
}

export function drawTimberProps(painter, { game, backdrop, mission, cameraX }) {
  const colors = rideColors(mission.theme);
  const art = artOf(backdrop, colors, mission.theme);
  const inView = ({ x }) => x > cameraX - MARGIN && x < cameraX + VIEW_WIDTH + MARGIN;

  for (const prop of (game.timberProps ?? []).filter(inView)) {
    const name = prop.state === 'fallen' ? art.names.propFallen : art.names.prop;
    const picture = pictureNow(art.tiles, name && lookOf(name, prop.look), game.tickCount);
    if (!picture) {
      continue;
    }

    const spot = { left: Math.round(prop.x - picture.width / 2), top: prop.floor - picture.height };
    drawDanger(painter, { prop, game });
    if (prop.state === 'giving') {
      drawGiving(painter, { prop, picture, spot, game, color: colors.dust });
    } else {
      painter.context.drawImage(picture, spot.left, spot.top);
    }
  }
}
