import { BOMB_AT } from '../../data/enemies/siege-brute-beats.js';
import { SIEGE_FX_SIZE } from '../../data/siege-brute-fx-sprites.js';
import { warnShare } from '../../sim/hazards/siege-brute-bomb.js';
import { WAVE } from '../../sim/hazards/siege-brute-wave.js';
import { drawFirePit } from './fire-pit-mark.js';
import { drawFxFrame, fxFrameAt } from './fx-sheets.js';

const FRESH = 6;
const SPARKS = [1, 2, 3, 2];

const drawFrame = (painter, sheets, shown) =>
  drawFxFrame(painter, sheets, { scale: SIEGE_FX_SIZE, ...shown });

function drawBullet(painter, { x, y, time, direction }, sheets) {
  const frame = time < FRESH ? 0 : SPARKS[(time >> 2) % SPARKS.length];
  drawFrame(painter, sheets, { name: 'siegeBullet', frame, x, y, facing: -direction });
}

function waveFrame({ time, sinksAt }) {
  if (time < WAVE.rises) {
    return 0;
  }

  return time < sinksAt ? 1 + ((time >> 2) % 2) : 3;
}

function drawWave(painter, wave, sheets) {
  const { x, y, direction, time, sinksAt } = wave;
  const sinks = Math.max(0, (time - sinksAt) / WAVE.sinks);
  if (sinks < 0.5 || (time >> 1) % 2 === 0) {
    const frame = waveFrame(wave);
    drawFrame(painter, sheets, { name: 'siegeWave', frame, x, y: y + 1, facing: -direction });
  }
}

// once it is down, its blast is a burst of its own (siege-brute-bomb.js)
function drawBomb(painter, bomb, sheets) {
  if (bomb.time < BOMB_AT.warn) {
    const { x, y } = bomb;
    const frame = fxFrameAt('siegeBomb', bomb.time);
    drawFrame(painter, sheets, { name: 'siegeBomb', frame, x, y });
  }
}

function drawBombMark(painter, bomb, sheets) {
  if (bomb.time < BOMB_AT.warn) {
    const mark = { x: bomb.to.x, floor: bomb.to.y, half: BOMB_AT.half, share: warnShare(bomb) };
    drawFirePit(painter, sheets, { ...mark, tick: bomb.time });
  }
}

export const SIEGE_BRUTE_DRAWERS = {
  siegeBullet: drawBullet,
  siegeWave: drawWave,
  siegeBomb: drawBomb,
};

export const SIEGE_BRUTE_MARKS = { siegeBomb: drawBombMark };
