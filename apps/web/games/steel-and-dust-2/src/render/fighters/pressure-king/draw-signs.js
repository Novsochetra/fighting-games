import { HARPOON_AT } from '../../../data/enemies/pressure-king-beats.js';
import { FX_SPRITES, WORLD_SIZE } from '../../../data/fx-sprites.js';
import { harpoonRow } from '../../../sim/hazards/pressure-king-harpoon.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';
import { drawHeat } from '../../fx/pressure-king-heat.js';
import { drawFloorMark } from '../../fx/pressure-king-marks.js';

const STREAKS = { step: 54, runs: 2.4, shownBy: 2.4 };

// how far from his muzzle the point of each streak is by now, the first first
export function streaksOn({ from, to, share }, time) {
  const shown = Math.abs(to - from.x) * Math.min(1, share * STREAKS.shownBy);
  const streaks = [];
  for (let far = (time * STREAKS.runs) % STREAKS.step; far < shown; far += STREAKS.step) {
    streaks.push(Math.round(far));
  }

  return streaks;
}

// on its way down a streak is laid in upright slices, its point first, so that it bends as the harpoon's way does
function bendStreak({ context }, sheets, { line, way, far, frame }) {
  const { frameWidth, frameHeight, anchorY } = FX_SPRITES.kingStreak;
  for (let i = 0; i < Math.min(frameWidth, far); i++) {
    const x = Math.round(line.from.x) + way * (far - i);
    const y = Math.round(harpoonRow(line, far - i)) - anchorY;
    context.drawImage(
      ...[sheets.images.kingStreak, frame * frameWidth + i, 0, 1, frameHeight],
      ...[x, y, 1, frameHeight],
    );
  }
}

function drawHarpoonWay(painter, sheets, line, time) {
  if (!sheets.ready.kingStreak) {
    return;
  }

  const way = Math.sign(line.to - line.from.x);
  const { frameWidth, frames } = FX_SPRITES.kingStreak;
  streaksOn(line, time).forEach((far, i) => {
    const frame = i % frames;
    if (far < HARPOON_AT.drops + frameWidth) {
      bendStreak(painter, sheets, { line, way, far, frame });
      return;
    }

    const at = { x: Math.round(line.from.x) + way * far, y: Math.round(line.row) };
    drawFxFrame(painter, sheets, {
      ...at,
      ...{ name: 'kingStreak', frame, facing: -way, scale: WORLD_SIZE },
    });
  });
}

export function drawSigns(painter, sheets, { duel }) {
  const { mark, line, run, time } = duel;
  if (mark) {
    drawFloorMark(painter, sheets, { ...mark, time });
  }

  if (line) {
    drawHarpoonWay(painter, sheets, line, time);
  }

  if (run) {
    drawHeat(painter, sheets, { ...run, time });
  }
}
