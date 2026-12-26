import { describe, expect, it, vi } from 'vitest';

// Bug: a raider rising from behind a cover had the cover drawn again over him for his first ticks
// out, and over the hero too, so the hero walked behind the boat, the hut and the boulder until
// the raider was clear of it (Koh Rong, round 4)
const drawn = [];
vi.mock('../../../src/render/draw-fighters.js', () => ({
  drawFighters: () => drawn.push('fighters'),
  drawHeroesOver: () => drawn.push('heroes'),
}));
vi.mock('../../../src/render/fighters/ap-on-stone.js', () => ({ drawApOnStone: () => {} }));
vi.mock('../../../src/render/scene/fighter-light.js', () => ({ drawFighterLight: () => {} }));
vi.mock('../../../src/render/fighters/ap-thorn-light.js', () => ({ drawApThornLight: () => {} }));
vi.mock('../../../src/render/scene/cover-stir.js', () => ({
  drawCoversOver: (_painter, { game }) => drawn.push('cover') && game.coverRising,
}));

const { drawFightersOnRoad } = await import('../../../src/render/fighters-on-road.js');

describe('a cover a raider rises from behind', () => {
  it('is drawn over the raiders and under the heroes', () => {
    drawn.length = 0;

    drawFightersOnRoad(
      {},
      { game: { coverRising: true, effects: [] }, view: {}, mission: {}, cameraX: 0 },
    );

    expect(drawn).toEqual(['fighters', 'cover', 'heroes']);
  });

  it('draws the heroes once when no cover is drawn over anyone', () => {
    drawn.length = 0;

    drawFightersOnRoad(
      {},
      { game: { coverRising: false, effects: [] }, view: {}, mission: {}, cameraX: 0 },
    );

    expect(drawn).toEqual(['fighters', 'cover']);
  });
});
