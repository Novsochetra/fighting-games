import { describe, expect, it } from 'vitest';
import { drawLaps, drawMarks } from '../../../../../src/render/scene/flood/flood-marks.js';
import { floodArt, namesOf, partOf, sketchContext } from '../../../../support/flood-art.js';
import { MARKS } from '../../../../../src/render/scene/flood/water-sheet.js';
import { createFloodGame, rowAt } from '../../../../support/flood-game.js';

const { image } = floodArt().looks.canal;

function marks(rise, change = () => {}) {
  const { game, flood, hero } = createFloodGame(rise);
  Object.assign(hero, { x: 200, y: 184, vx: 0, airborne: false });
  change({ hero, flood });
  const context = sketchContext();
  drawMarks(context, [flood], { game, image });

  return context;
}

describe('what stirs the flood', () => {
  it('is a ring round legs that stand in it, none round dry ones or a leap', () => {
    expect(namesOf(marks(8))).toEqual(['wade']);
    expect(namesOf(marks(-8))).toEqual([]);
    expect(namesOf(marks(8, ({ hero }) => (hero.airborne = true)))).toEqual([]);
  });

  it('is a wake behind legs that go, turned with them', () => {
    const right = marks(8, ({ hero }) => (hero.vx = 2)).drawn[0];
    const left = marks(8, ({ hero }) => (hero.vx = -2)).drawn[0];
    expect([right, left].map(partOf)).toEqual(['wake', 'wake-back']);
    expect(200 - right.at[4]).toBe(left.at[4] + MARKS.wake[1] - 200);
  });

  it('plays its splashes and rings on the line, and the crest of a surge', () => {
    const stirs = [
      { kind: 'splash', x: 150, time: 3 },
      { kind: 'plunge', x: 300, time: 0 },
      { kind: 'ring', x: 120, time: 20 },
    ];
    const context = marks(-8, ({ flood }) => {
      Object.assign(flood, { stirs, surge: { x: 260, leads: true } });
    });
    expect(namesOf(context)).toEqual(['surge', 'splash-s', 'splash-l', 'ring']);
    const [surge] = context.drawn;
    expect(surge.at[4]).toBeLessThan(260);
    expect(surge.at[5] + MARKS.surge[4]).toBe(rowAt(-8));
  });

  it('laps against a wall from the side the water lies on', () => {
    const context = sketchContext();
    const edges = [
      { x: 200, side: -1 },
      { x: 300, side: 1 },
      { x: 900, side: 1 },
    ];
    drawLaps(context, { edges, row: 176, from: 100, to: 500 }, { image, tick: 0 });
    expect(context.drawn.map((blit) => [partOf(blit), blit.at[4]])).toEqual([
      ['lap', 186],
      ['lap-back', 300],
    ]);
  });
});
