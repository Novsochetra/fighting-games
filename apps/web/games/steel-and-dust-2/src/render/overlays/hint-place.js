import { VIEW_WIDTH } from '../../config.js';
import { HINTS } from '../../data/hints.js';
import { bodyPoint } from '../../sim/fighters/body-point.js';
import { callBox, sideFor } from '../hud/boss-call.js';
import { framedBox } from '../hud/boss-bar.js';
import { bossNameBox } from '../hud/boss-words.js';
import { evenLines } from '../hud/even-lines.js';
import { loudWords } from '../hud/loud-words.js';
import { HUD_BOTTOM } from '../hud/top-bar.js';
import { textWidth } from '../text/draw-text.js';

const UNDER_PANELS = { x: VIEW_WIDTH / 2, y: HUD_BOTTOM + 8 };
// of its words' row, in the place of a boss's bar
const AT_FOOT = 5;
const PLATE = { over: 4, height: 13, aside: 6 };
// from one line of it to the next
export const HINT_LINE = 9;
// where its plate ends at either side of the sky, the right one clear of a combo
const SKY = { left: 8, right: 332, top: HUD_BOTTOM + 10 };
const ACROSS = { left: 'right', right: 'left' };
// a boss's head and shoulders, round the point his head is at
const HEAD = { half: 16, over: 8, under: 24 };

const isFought = ({ boss }) => Boolean(boss) && boss.state !== 'ko' && !boss.entering;

// the words that lie low belong there alone
const isWrittenLow = ({ boss, banner }) => Boolean(boss?.yielding || banner?.low);

// a hint lies just under the panels; on a road that fills its sky (`outlinedWords`) it lies at the picture's foot
// instead, under everyone's feet and between a phone's stick and its buttons
function placeOf(game) {
  if (!loudWords(game).outlined) {
    return UNDER_PANELS;
  }

  const { x, y, width } = framedBox(game.device);

  return { x: Math.round(x + width / 2), y: y + AT_FOOT };
}

// a touch player steering with a skin's d-pad reads of the d-pad (the screen fit marks it)
function hintText(hint, device) {
  if (!device.touchUsed && !device.coarsePointer) {
    return hint.keys;
  }

  return (device.steersWithDpad && HINTS[hint.id]?.dpad) || hint.touch;
}

function plated(lines, { x, y }) {
  const width = Math.max(...lines.map((line) => textWidth(line, 1)));

  return {
    ...{ lines, x, y },
    box: {
      left: x - width / 2 - PLATE.aside,
      top: y - PLATE.over,
      width: width + PLATE.aside * 2,
      height: PLATE.height + (lines.length - 1) * HINT_LINE,
    },
  };
}

function hangAt(lines, side) {
  const half = Math.ceil(Math.max(...lines.map((line) => textWidth(line, 1))) / 2) + PLATE.aside;
  const x = side === 'left' ? SKY.left + half : SKY.right - half;

  return plated(lines, { x, y: SKY.top });
}

function hidesHead({ left, top, width, height }, { boss, camera }) {
  if (!boss.def.head) {
    return false;
  }

  const { x, y } = bodyPoint(boss, boss.def.head);
  const middle = x - camera.x;
  const isAcross = middle + HEAD.half > left && middle - HEAD.half < left + width;

  return isAcross && y + HEAD.under > top && y - HEAD.over < top + height;
}

// while a boss is fought his floor is read for where he strikes: the hint hangs in the free sky on two lines, on the
// side it took first until he flies in under it, and waits while the plate of his call or of his name hangs there
function overFight(game, text) {
  if (callBox(game) || bossNameBox(game)) {
    return null;
  }

  const { hint, boss, camera } = game;
  const lines = evenLines(text);
  hint.side ??= sideFor(boss.x - camera.x);
  const [here, across] = [hint.side, ACROSS[hint.side]].map((side) => hangAt(lines, side));
  if (!hidesHead(here.box, game) || hidesHead(across.box, game)) {
    return here;
  }

  hint.side = ACROSS[hint.side];

  return across;
}

// the hint of this moment, where its lines go and the plate under them; null where there is none
export function hintShown(game) {
  const { hint, device } = game;
  const { outlined } = loudWords(game);
  if (!hint || (outlined && isWrittenLow(game))) {
    return null;
  }

  const text = hintText(hint, device).toUpperCase();

  return outlined && isFought(game) ? overFight(game, text) : plated([text], placeOf(game));
}
