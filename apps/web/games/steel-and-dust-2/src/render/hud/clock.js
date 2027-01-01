import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { currentZone } from '../../sim/stage/mission.js';
import { drawText, textWidth } from '../text/draw-text.js';
import { drawPlaque } from './hud-frames.js';
import { drawClearing } from './plate-share.js';
import { LOWER_BOX, TOP_BAR_HEIGHT } from './top-bar.js';

const DIGIT_SCALE = 2;
const PADDING = 6;
// wide enough for any clock under 100 minutes, so the plaque keeps still as the minutes pass
const MIN_CLOCK_WIDTH = 50;

export function formatClock(ticks) {
  const seconds = Math.floor(ticks / 60);

  return `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`;
}

// a wave with nobody in it only holds a zone open (a boat's way in to land): it is not counted, nor is a boss
export function waveText(game) {
  const { waveIndex } = game.stage;
  const zone = currentZone(game);
  if (!game.arena || !zone || waveIndex < 0) {
    return null;
  }

  const count = zone.waves.filter(({ kinds }) => kinds.length > 0).length - (zone.boss ? 1 : 0);
  const isHisTurn = Boolean(zone.boss) && waveIndex >= count;

  return count > 0 && !isHisTurn ? `WAVE ${Math.min(waveIndex + 1, count)}/${count}` : null;
}

function centeredBox({ width, y, height }) {
  return { x: Math.round((VIEW_WIDTH - width) / 2), y, width, height };
}

export function clockPlaque(text) {
  const width = Math.max(MIN_CLOCK_WIDTH, textWidth(text, DIGIT_SCALE) + PADDING * 2);

  return centeredBox({ width, y: 0, height: TOP_BAR_HEIGHT });
}

function drawWave(painter, game, view) {
  const text = waveText(game);
  if (!text) {
    return;
  }

  const box = centeredBox({ width: textWidth(text, 1) + PADDING * 2, ...LOWER_BOX });
  const place = { x: VIEW_WIDTH / 2, y: box.y + 5, color: COLORS.sand, align: 'center' };
  drawClearing(painter, game, {
    box,

    draw: (share) => {
      drawPlaque(painter, view.hudFrames, 'score', { ...box, share });
      drawText(painter, text, place);
    },
  });
}

function drawDigits(painter, text) {
  drawText(painter, text, {
    x: VIEW_WIDTH / 2,
    y: (TOP_BAR_HEIGHT - 5 * DIGIT_SCALE) / 2,
    color: COLORS.sand,
    scale: DIGIT_SCALE,
    align: 'center',
  });
}

// the run's clock in the middle of the top, an arcade timer with no label
export function drawClock(painter, game, view) {
  const text = formatClock(game.playTime);
  const box = clockPlaque(text);
  drawClearing(painter, game, {
    box,

    draw: (share) => {
      drawPlaque(painter, view.hudFrames, 'score', { ...box, share });
      drawDigits(painter, text);
    },
  });
  drawWave(painter, game, view);
}
