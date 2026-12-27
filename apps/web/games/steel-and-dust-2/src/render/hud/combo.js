import { COLORS } from '../../art/colors.js';
import { HUD_COLORS } from '../../art/hud-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { comboRank } from '../../sim/combat/combo.js';
import { missionOf } from '../../sim/stage/mission.js';
import { drawText, textWidth } from '../text/draw-text.js';
import { callBox } from './boss-call.js';
import { loudWords } from './loud-words.js';

const RIGHT = VIEW_WIDTH - 8;

const drawEdgedText = (painter, value, look) => drawText(painter, value, { ...look, edged: true });

// on a road all of a pale colour (`edgedWords`) they have an edge round them, and keep clear of the purse over them
const EDGED = { draw: drawEdgedText, top: 48 };

const wordsOf = (game) => ({ ...loudWords(game), ...(missionOf(game).edgedWords && EDGED) });

function comboColor(count) {
  if (count >= 20) {
    return COLORS.salmon;
  }

  return count >= 10 ? COLORS.amber : COLORS.butter;
}

function jitterStep(tickCount) {
  return tickCount & 1 ? 1 : -1;
}

// the thin bar under the counter is the time left to land the next hit
function drawTimeLeft(painter, { combo, color, y, outlined }) {
  const width = 40;
  const left = Math.round((width * combo.timer) / 110);
  if (outlined) {
    painter.use(COLORS.outline).rect(RIGHT - width - 1, y - 1, width + 2, 4);
  }

  painter.use(HUD_COLORS.barBack).rect(RIGHT - width, y, width, 2);
  painter.use(color).rect(RIGHT - left, y, left, 2);
}

function drawLiveCombo(painter, { combo, tickCount }, words) {
  const bumped = combo.bump > 3;
  const scale = bumped ? 4 : 3;
  const color = comboColor(combo.count);
  const jitter = bumped ? jitterStep(tickCount) : 0;
  const { draw, top, bar, outlined } = words;
  const below = top + scale * 5;
  draw(painter, combo.count, { x: RIGHT + jitter, y: top, color, scale, align: 'right' });
  draw(painter, 'HITS', { x: RIGHT, y: below + 3, color: COLORS.sand, align: 'right' });
  const rank = comboRank(combo.count);
  if (rank) {
    draw(painter, rank, { x: RIGHT, y: below + 11, color, align: 'right' });
  }

  draw(painter, `${Math.round(combo.damage)} DMG`, {
    x: RIGHT,
    y: below + 19,
    color: COLORS.lilac,
    align: 'right',
  });
  drawTimeLeft(painter, { combo, color, y: below + bar, outlined });
}

function slideOffset(time) {
  if (time < 8) {
    return (8 - time) * 6;
  }

  return time > 96 ? (time - 96) * 8 : 0;
}

// the results of the combo that just ended slide in and out
function drawComboResult(painter, { comboResult: result, tickCount }, { draw, top, results }) {
  const x = RIGHT + slideOffset(result.time);
  const [hitsY, rankY, damageY, bestY] = results.map((row) => top + row);
  draw(painter, `${result.count} HIT COMBO`, {
    x,
    y: hitsY,
    color: COLORS.butter,
    align: 'right',
  });
  if (result.rank) {
    const color = result.count >= 20 ? COLORS.salmon : COLORS.amber;
    draw(painter, result.rank, { x, y: rankY, color, scale: 2, align: 'right' });
  }

  draw(painter, `${Math.round(result.damage)} DMG`, {
    x,
    y: damageY,
    color: COLORS.lilac,
    align: 'right',
  });
  if (result.best && (tickCount >> 3) & 1) {
    draw(painter, 'NEW BEST!', { x, y: bestY, color: COLORS.mint, align: 'right' });
  }
}

const boxFrom = (lines, top, height) => {
  const width = Math.max(...lines.map(([text, scale]) => textWidth(String(text), scale)));

  return { left: RIGHT - width - 1, top: top - 1, width: width + 2, height };
};

// what the combo takes of the sky at its widest: what else is written keeps off it
export function comboBox(game) {
  const { combo, comboResult: result } = game;
  const { top, bar } = wordsOf(game);
  const damage = [`${Math.round((combo.count >= 2 ? combo : (result ?? combo)).damage)} DMG`, 1];
  if (combo.count >= 2) {
    return boxFrom([[combo.count, 4], [comboRank(combo.count), 1], damage], top, bar + 22);
  }

  return result
    ? boxFrom([[`${result.count} HIT COMBO`, 1], [result.rank, 2], damage], top, 44)
    : null;
}

// a boss's call beside it is the greater news: what is over waits for no one, and is not written into that
const isUnderCall = (game) => callBox(game)?.side === 'right';

export function drawCombo(painter, game) {
  if (game.combo.count >= 2) {
    drawLiveCombo(painter, game, wordsOf(game));
  } else if (game.comboResult && !isUnderCall(game)) {
    drawComboResult(painter, game, wordsOf(game));
  }
}
