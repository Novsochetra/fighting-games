import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { textWidth } from '../text/draw-text.js';
import { evenLines } from './even-lines.js';
import { drawLoudText, loudWords } from './loud-words.js';

// the middles of the two plates: the left one clear of a boss in the middle of the sky with his wings up, the
// right one of the combo beside it as well
const SIDES = { left: 55, right: 284 };
const TOP = 52;
const SCALE = 2;
const LINE = 14;
const PAD = { x: 8, y: 6 };
const SLIDE = { ticks: 6, by: 10 };
const BLINKS_FOR = 12;

// the free side of the sky for one in a place of the screen
export const sideFor = (bossX) => (bossX > VIEW_WIDTH / 2 - 10 ? 'left' : 'right');

const isGoing = ({ time, lasts }) => lasts - time < BLINKS_FOR && (time >> 1) % 2 === 1;

function callOf(game) {
  const calls = game.floaters.filter((floater) => floater.lasts);
  const call = calls[calls.length - 1];
  if (!call || !loudWords(game).outlined || game.boss?.yielding) {
    return null;
  }

  call.side ??= sideFor(call.x - game.camera.x);

  return call;
}

function boxOf({ text, side }) {
  const lines = evenLines(text);
  const half = Math.ceil(Math.max(...lines.map((line) => textWidth(line, SCALE))) / 2) + PAD.x;
  const height = lines.length * LINE - (LINE - 5 * SCALE) + PAD.y * 2;

  return { left: SIDES[side] - half, top: TOP, width: half * 2, height, lines, side };
}

// the plate of his call while it stands there; null when he calls nothing, or is beaten
export function callBox(game) {
  const call = callOf(game);

  return call && boxOf(call);
}

function drawCall(painter, { time, color, ...call }) {
  const { left, top, width, height, lines, side } = boxOf(call);
  const slide = Math.max(0, SLIDE.ticks - time) * SLIDE.by * (side === 'left' ? -1 : 1);
  const box = [left + slide, top, width, height];

  painter.alpha(0.8).use(COLORS.night);
  painter.rect(...box);
  painter
    .alpha(1)
    .use(COLORS.amber)
    .outline(...box);
  lines.forEach((line, i) => {
    const y = TOP + PAD.y + i * LINE;
    const x = SIDES[side] + slide;
    drawLoudText(painter, line, { x, y, scale: SCALE, color, align: 'center' });
  });
}

// what a boss calls as he gathers his greatest move, on a plate at the free side of the sky, where a word
// over his head would lie on his own wings (`outlinedWords`)
export function drawBossCall(painter, game) {
  const call = callOf(game);
  if (call && !isGoing(call)) {
    drawCall(painter, call);
  }
}
