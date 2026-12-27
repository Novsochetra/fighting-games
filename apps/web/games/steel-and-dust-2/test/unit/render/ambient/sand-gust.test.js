import { describe, expect, it } from 'vitest';
import { drawSandGust } from '../../../../src/render/scene/ambient/sand-gust.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const WISPS = ['#ffeecc', '#ddbb88', '#aa8866'];
const colors = { windWisps: WISPS, leaves: ['#884422'] };
const boss = { state: 'attack' };
const galeOf = (strength) => ({ from: 60, warn: 60, until: 160, strength, boss });
const FLAT = { heights: null, platforms: [], water: [] };

function draw(tick, { gale = null, effect = {} } = {}) {
  const { painter, drawn, rects } = pictureRecorder();
  const game = {
    ...{ tickCount: tick, missionIndex: 0, camera: { x: 0 }, stage: { zoneIndex: 0 } },
    ...{ gale, terrain: FLAT },
  };
  drawSandGust(painter, { effect: { kind: 'sandGust', ...effect }, tick, colors, game });

  return { drawn, rects };
}

describe('a gust as the sim tells it', () => {
  it('is nothing on a calm road, or on the title', () => {
    expect(draw(30)).toEqual({ drawn: [], rects: [] });

    const { painter, drawn } = pictureRecorder();
    drawSandGust(painter, { effect: {}, tick: 0, colors, game: null });
    expect(drawn).toEqual([]);
  });

  const wispsAt = (tick, { strength = -0.4, rows } = {}) =>
    draw(tick, { gale: galeOf(strength), effect: rows ? { rows } : {} }).rects.filter(({ color }) =>
      WISPS.includes(color),
    );
  const middleOf = (rects) => rects.reduce((sum, { x }) => sum + x, 0) / rects.length;

  it('goes the way of the wind', () => {
    const goes = (strength) =>
      middleOf(wispsAt(101, { strength })) - middleOf(wispsAt(100, { strength }));

    expect(goes(0.4)).toBeGreaterThan(0);
    expect(goes(-0.4)).toBeLessThan(0);
  });

  it('keeps its wisps between its rows, all of them solid, and lets them die away at the end', () => {
    const rows = [50, 112];
    const [blowing, over] = [wispsAt(120, { rows }), wispsAt(159, { rows })];

    expect(blowing.every(({ y }) => y >= 45 && y <= 118)).toBe(true);
    expect(blowing.every(({ alpha }) => alpha === 1)).toBe(true);
    expect(over.length).toBeLessThan(blowing.length / 3);
  });
});
