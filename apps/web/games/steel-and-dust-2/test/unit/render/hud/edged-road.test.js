import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { drawFloaters } from '../../../../src/render/fx/floaters.js';
import { drawBanner } from '../../../../src/render/hud/alerts.js';
import { drawCombo } from '../../../../src/render/hud/combo.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const indexOf = (theme) => MISSIONS.findIndex((mission) => mission.theme === theme);
const [PALE, OTHER] = [indexOf('neakPean'), indexOf('phnomDa')];
const NUMBER = { x: 0, y: 100, text: '12', color: 'gold', time: 20 };

function drawn(draw) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context));

  return log;
}

const darkPasses = (log) => log.filter((call) => call === `fillStyle=${COLORS.outline}`).length;
const topOf = (log) =>
  Math.min(
    ...log
      .filter((call) => call.startsWith('fillRect'))
      .map((call) => Number(call.slice(9).split(',')[1])),
  );

const comboOn = (missionIndex) =>
  drawn((painter) =>
    drawCombo(painter, {
      missionIndex,
      combo: { count: 3, bump: 0, damage: 20, timer: 60 },
      tickCount: 0,
    }),
  );
const bannerOn = (missionIndex, place) =>
  drawn((painter) =>
    drawBanner(painter, {
      missionIndex,
      banner: { text: 'A', color: 'red', time: 60, startTime: 80, place },
    }),
  );

describe('the words on a road all of a pale colour', () => {
  it('have an edge round every number of a fight, not its great words alone', () => {
    const passes = (looks) =>
      darkPasses(drawn((painter) => drawFloaters(painter, [NUMBER], looks)));

    expect(passes({ all: true })).toBe(2);
    expect(passes({ edged: true })).toBe(1);
    expect(passes({})).toBe(1);
  });

  it('leave a fine number its edge alone, and let it climb as far as it asks', () => {
    const fine = { ...NUMBER, fine: true, rise: 1.6 };
    const show = (floater) => drawn((painter) => drawFloaters(painter, [floater], { all: true }));

    expect(darkPasses(show(fine))).toBe(1);
    expect(topOf(show(NUMBER)) - topOf(show(fine))).toBe(14);
  });

  it('count the hits lower down, clear of the purse, and nowhere else', () => {
    expect(topOf(comboOn(OTHER))).toBe(40);
    expect(topOf(comboOn(PALE))).toBe(47);
  });

  it('name a place with an edge, where the banner is put', () => {
    expect(darkPasses(bannerOn(PALE))).toBe(2);
    expect(darkPasses(bannerOn(OTHER))).toBe(1);

    const low = topOf(bannerOn(OTHER, { x: 100, y: 120, scale: 3 }));
    expect(low - topOf(bannerOn(OTHER))).toBe(42);
  });
});
