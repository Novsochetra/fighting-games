import { LAMP_SMOKE } from '../../art/lure-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { LAMPS } from '../../data/lamps.js';
import { drawFx } from './ambient/fx-sprite.js';

const PUFFS = 7;
const PUFF_EVERY = 4;
const PUFF_LIFE = 42;
const WICK = 34;
// the road's own picture of it: so many frames, the wick in the middle of its foot
const PICTURE = { name: 'smoke-out', frames: 7 };

// the smoke of a flame that went out so many ticks ago: a thread of small puffs that leans, spreads
// and thins as it climbs
export function smokePuffs({ x, y, out }) {
  const puffs = [];
  for (let i = 0; i < PUFFS; i++) {
    const age = out - i * PUFF_EVERY;
    if (age >= 0 && age < PUFF_LIFE) {
      const share = age / PUFF_LIFE;
      const lean = Math.sin(age / 9 + i * 0.6 + x) * 3 * share + 4 * share * share;
      const size = share < 0.35 ? 1 : 2;

      puffs.push({ x: x + lean, y: y - 2 - age * 0.62, size, alpha: 0.5 * (1 - share) });
    }
  }

  return puffs;
}

const isSmoking = ({ out }) => out !== null && out < LAMPS.smoke;

function drawPicture(painter, sprites, { x, y, out }) {
  const name = `${PICTURE.name}-${Math.floor((out / LAMPS.smoke) * PICTURE.frames)}`;
  const { width = 0, height = 0 } = sprites?.[name]?.image ?? {};
  const box = { x: x - (width >> 1), y: y - height + 1, blend: 'source-over' };

  return drawFx(painter, sprites, name, box);
}

function drawPuffs(painter, lamp) {
  painter.use(LAMP_SMOKE.smoke);
  for (const { x, y, size, alpha } of smokePuffs(lamp)) {
    painter.alpha(alpha).rect(x, y, size, size);
  }
}

function drawWick(painter, { x, y, out }) {
  if (out < WICK) {
    painter.use(LAMP_SMOKE.wick).alpha(1 - out / WICK);
    painter.rect(x, y, 1, 1);
  }
}

export function drawLampSmoke(painter, { lamps = [], sprites, cameraX }) {
  const near = ({ x }) => x > cameraX - 20 && x < cameraX + VIEW_WIDTH + 20;
  for (const lamp of lamps.filter((each) => isSmoking(each) && near(each))) {
    if (!drawPicture(painter, sprites, lamp)) {
      drawPuffs(painter, lamp);
    }

    drawWick(painter, lamp);
    painter.alpha(1);
  }
}
