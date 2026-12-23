import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../src/art/colors.js';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { drawBanner } from '../../../src/render/hud/alerts.js';
import { createPainter } from '../../../src/render/painter.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const missionOf = (theme) => MISSIONS.findIndex((mission) => mission.theme === theme);

// the banner as it stands once it has slid in
function drawnOn(theme, banner) {
  const { context, log } = createRecordingContext(null);
  const settled = { color: COLORS.sand, time: 60, startTime: 80, ...banner };
  drawBanner(createPainter(context), {
    missionIndex: missionOf(theme),
    banner: settled,
    clearTime: 0,
  });

  return log.filter((call) => call.startsWith('fillRect')).map(boxOf);
}

function boxOf(call) {
  const [x, y, width] = call.slice(9).split(',').map(Number);

  return { x, y, width };
}

const middleOf = (boxes) => {
  const lefts = boxes.map((box) => box.x);

  return (Math.min(...lefts) + Math.max(...boxes.map((box) => box.x + box.width))) / 2;
};

describe('the name of a place or a boss', () => {
  it('has a dark line all round its letters where the mission asks for one', () => {
    const plain = drawnOn('phnomDa', { text: 'A' });
    const edged = drawnOn('bengMealea', { text: 'A' });
    expect(new Set(plain.map((box) => box.width))).toEqual(new Set([3]));

    // plain letters are laid twice, their shadow and themselves, and the edge goes between the two
    const letters = plain.slice(plain.length / 2);
    const line = edged.slice(letters.length, -letters.length);
    expect(line).toEqual(letters.map(({ x, y }) => ({ x: x - 1, y: y - 1, width: 5 })));
  });

  it('is asked for by no mission before Beng Mealea', () => {
    const asking = MISSIONS.filter((mission) => mission.edgedNames).map((mission) => mission.theme);
    expect(asking).toEqual(['bengMealea']);
  });

  it('stands in the middle of the picture unless it is given a place', () => {
    const middle = middleOf(drawnOn('phnomDa', { text: 'AAA' }));
    const placed = middleOf(drawnOn('phnomDa', { text: 'AAA', x: 100 }));
    expect(placed - middle).toBe(100 - VIEW_WIDTH / 2);
  });
});
