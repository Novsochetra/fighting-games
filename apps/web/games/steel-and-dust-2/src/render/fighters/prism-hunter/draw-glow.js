import { CORE } from '../../../data/enemies/prism-hunter-places.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';
import { drawTurning } from '../../fx/prism-hunter-light.js';

const HALF_OPEN = 0.5;
const SLIDES = 8;
const KNEELING_CORE = { ahead: 2, up: 46 };

const from = ({ facing }, { x, y }, { ahead, up }) => ({ x: x + facing * ahead, y: y - up });

export function drawFan(painter, sheets, { boss, at }) {
  const { blaze } = boss.duel;
  if (blaze <= 0) {
    return;
  }

  const spot = { ...from(boss, at, CORE), facing: boss.facing };
  const shoots = blaze < 1 ? (1 - blaze) * SLIDES : 0;
  drawFxFrame(painter, sheets, {
    ...spot,
    ...{ name: 'hunterFan', frame: blaze < HALF_OPEN ? 0 : 1, y: spot.y + shoots },
  });
}

export function drawHeat(painter, sheets, { boss, at }) {
  const { isOpen, time: tick } = boss.duel;
  if (isOpen) {
    drawTurning(painter, sheets, { ...from(boss, at, KNEELING_CORE), name: 'hunterLeak', tick });
  }
}
