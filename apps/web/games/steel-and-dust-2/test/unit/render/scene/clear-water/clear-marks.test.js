import { describe, expect, it } from 'vitest';
import { drawLaps, drawMarks } from '../../../../../src/render/scene/clear-water/clear-marks.js';
import { clearArt } from '../../../../support/clear-art.js';
import { namesOf, sketchContext } from '../../../../support/flood-art.js';
import { createFloodGame } from '../../../../support/flood-game.js';

function marks(rise, change = () => {}) {
  const { game, flood, hero } = createFloodGame(rise);
  Object.assign(hero, { x: 200, y: 184, vx: 0, airborne: false });
  change({ hero, flood });
  const context = sketchContext();
  drawMarks(context, [flood], { game, art: clearArt() });

  return context;
}

describe('what stirs a clear water', () => {
  it('is a ring round legs that stand in it, none round dry ones or a leap', () => {
    expect(namesOf(marks(8))).toEqual(['wade']);
    expect(namesOf(marks(-8))).toEqual([]);
    expect(namesOf(marks(8, ({ hero }) => (hero.airborne = true)))).toEqual([]);
  });

  it('is a wake behind legs that go, turned with them', () => {
    expect(namesOf(marks(8, ({ hero }) => (hero.vx = 2)))).toEqual(['wake']);
    expect(namesOf(marks(8, ({ hero }) => (hero.vx = -2)))).toEqual(['wake turned']);
  });

  it('lies between the walls of a basin, never on their stone', () => {
    const [open] = marks(8).drawn;
    const [walled] = marks(8, ({ flood }) => {
      Object.assign(flood, { basin: true, from: 190, to: 209 });
    }).drawn;
    const [cut, , wide, , x, y] = walled.at;

    expect(open.at).toHaveLength(2);
    expect([x, x + wide, y]).toEqual([190, 209, open.at[1]]);
    expect(open.at[0] + cut).toBe(190);
  });

  it('plays its splashes and rings on the line', () => {
    const stirs = [
      { kind: 'splash', x: 150, time: 3 },
      { kind: 'plunge', x: 300, time: 0 },
      { kind: 'ring', x: 120, time: 20 },
    ];
    expect(namesOf(marks(-8, ({ flood }) => Object.assign(flood, { stirs })))).toEqual([
      'splash-s',
      'splash-l',
      'ring',
    ]);
  });

  it('laps against a wall from the side the water lies on', () => {
    const context = sketchContext();
    const edges = [
      { x: 200, side: -1 },
      { x: 300, side: 1 },
      { x: 900, side: 1 },
    ];
    drawLaps(context, { edges, row: 176, from: 100, to: 500 }, { art: clearArt(), tick: 0 });
    expect(context.drawn.map(({ name, at }) => [name, at[0]])).toEqual([
      ['lap', 186],
      ['lap turned', 300],
    ]);
  });
});
