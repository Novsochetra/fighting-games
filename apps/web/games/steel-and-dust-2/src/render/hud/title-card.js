import { TITLE_CARD_COLORS } from '../../art/title-card.js';
import { drawCardLetter } from '../text/card-letter.js';
import { drawText, textWidth } from '../text/draw-text.js';
import { clearLayout } from './clear-layout.js';
import { letterAt, shineAt, typedLength } from './title-card-timing.js';

const LINE_GAP = 8;
// a title longer than this breaks at its spaces, a word a line
const LINE_LENGTH = 12;
const SUB_GAP = 10;
const SUB_SCALE = 2;
const LOUD_SUB_SCALE = 3;
const DUST_TICKS = 8;

function cardLines(text, { oneLine }) {
  const upper = text.toUpperCase();

  return upper.length > LINE_LENGTH && !oneLine ? upper.split(' ') : [upper];
}

function lineLetters(line, y, { x, scale }) {
  const left = x - Math.floor(textWidth(line, scale) / 2);

  return [...line]
    .map((char, i) => ({ char, x: left + i * 4 * scale, y }))
    .filter((letter) => letter.char !== ' ');
}

// every letter of a title, placed: its lines centered under one another round the place it is given,
// the letters counted across them so they fall in reading order
export function layoutCard(text, place = clearLayout().card) {
  const lines = cardLines(text, place);
  const step = 5 * place.scale + LINE_GAP;
  const height = lines.length * step - LINE_GAP;
  const top = Math.round(place.y - height / 2);
  const letters = lines.flatMap((line, i) => lineLetters(line, top + i * step, place));
  const left = Math.min(...letters.map((letter) => letter.x));

  return { letters, top, left, bottom: top + height, ...place };
}

// two specks kicked out from a letter's feet as it strikes
function drawStrikeDust(painter, { x, y, scale }, sinceHit) {
  if (sinceHit < 0 || sinceHit >= DUST_TICKS) {
    return;
  }

  const spread = 2 + sinceHit * 2;
  const size = sinceHit < DUST_TICKS / 2 ? 2 : 1;
  const top = y + 5 * scale - Math.floor(sinceHit / 2) - size;
  painter.use(TITLE_CARD_COLORS.dust);
  painter.rect(x - 1 - spread, top, size, size).rect(x + 3 * scale + spread, top, size, size);
}

// on a road whose skies are as pale as sand the line under the title is set in the title's own letters
function drawLoudSub(painter, { sub, card, typed }) {
  const scale = LOUD_SUB_SCALE;
  const letters = lineLetters(sub.toUpperCase(), card.bottom + SUB_GAP, { x: card.x, scale });
  const shown = typed - (sub.slice(0, typed).match(/ /g)?.length ?? 0);
  for (const letter of letters.slice(0, shown)) {
    drawCardLetter(painter, { ...letter, scale, hot: false, shine: null });
  }
}

function drawSub(painter, { sub, card, typed }) {
  const left = card.x - Math.floor(textWidth(sub, SUB_SCALE) / 2);
  drawText(painter, sub.slice(0, typed), {
    x: left,
    y: card.bottom + SUB_GAP,
    color: TITLE_CARD_COLORS.sub,
    scale: SUB_SCALE,
  });
}

// a mission's title stamped in a letter at a time, as the arcade run-and-guns call a mission
export function drawTitleCard(painter, { banner, age, place, loud = false }) {
  const card = layoutCard(banner.text, place);
  const { scale, outline } = card;
  const count = card.letters.length;
  const shine = shineAt(age, count);
  card.letters.forEach((letter, index) => {
    const fall = letterAt(age, index);
    if (fall) {
      drawStrikeDust(painter, { ...letter, scale }, fall.sinceHit);
      const { offset, hot } = fall;
      const shineFrom = card.left + card.top;
      drawCardLetter(painter, {
        ...letter,
        y: letter.y + offset,
        scale,
        outline,
        hot,
        shine,
        shineFrom,
      });
    }
  });
  if (banner.sub) {
    const typed = typedLength(age, count);
    (loud ? drawLoudSub : drawSub)(painter, { sub: banner.sub, card, typed });
  }
}
