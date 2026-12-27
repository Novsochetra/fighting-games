import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { textWidth } from '../text/draw-text.js';
import { drawLoudText } from './loud-words.js';

// the middle of the words on either side of the sky, under the panels
const SIDES = { left: 106, right: 284 };
const TOP = 58;
const SCALE = 3;
const PLATE = { x: 9, top: 5, height: 36 };
const NAME_Y = 11;
// half of him on open wings, and the air left between him and his name
const HALF_WINGS = 74;
const AIR = 6;
const SLIDE = { ticks: 6, by: 8 };

const plateHalf = (name) => textWidth(name, SCALE) / 2 + PLATE.x;

// where a boss's name goes: the side of the screen he is not on
export const freeSide = (bossX) => (bossX > VIEW_WIDTH / 2 ? 'left' : 'right');

export const isCrossed = ({ side, name, bossX }) =>
  Math.abs(bossX - SIDES[side]) < HALF_WINGS + AIR + plateHalf(name);

const isHisName = ({ banner, boss }) => Boolean(banner?.sub) && banner.text === boss?.def.name;

function plateOf({ text, sub, side }) {
  const half = Math.ceil(Math.max(plateHalf(text), textWidth(sub, 1) / 2 + PLATE.x));

  return { left: SIDES[side] - half, top: TOP - PLATE.top, width: half * 2, height: PLATE.height };
}

// his name's plate while it stands there: what else is written keeps off it
export const bossNameBox = ({ banner, boss }) =>
  isHisName({ banner, boss }) && banner.side && !banner.crossed ? plateOf(banner) : null;

// a flying boss on a painted sky swallows his own name, so it stands on the free side, cream on the hints'
// dark plate, and is gone before he comes there; false for any other banner
export function drawBossWords(painter, { banner, boss, camera }, age) {
  if (!isHisName({ banner, boss })) {
    return false;
  }

  const { name } = boss.def;
  const bossX = boss.x - camera.x;
  banner.side ??= freeSide(bossX);
  banner.crossed ||= isCrossed({ side: banner.side, name, bossX });
  if (!banner.crossed) {
    drawPlate(painter, banner, age);
  }

  return true;
}

function drawPlate(painter, { text: name, sub, side }, age) {
  const slide = Math.max(0, SLIDE.ticks - age) * SLIDE.by * (side === 'left' ? -1 : 1);
  const x = SIDES[side] + slide;
  const { left, top, width, height } = plateOf({ text: name, sub, side });
  const box = [left + slide, top, width, height];

  painter.alpha(0.75).use(COLORS.night);
  painter.rect(...box);
  painter
    .alpha(1)
    .use(COLORS.amber)
    .outline(...box);
  drawLoudText(painter, sub, { x, y: TOP, color: COLORS.sand, align: 'center' });
  drawLoudText(painter, name, {
    ...{ x, y: TOP + NAME_Y, scale: SCALE },
    ...{ color: COLORS.butter, align: 'center' },
  });
}
