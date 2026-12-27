import { beforeEach, describe, expect, it, vi } from 'vitest';

// Bug: as Krut called his Storm of Feathers in the dust, both fronts turned into plain boxes with upright
// edges: he is drawn once more over the dust, and the world was dimmed once more with him
const drawn = [];
vi.mock('../../../src/render/fighters/draw-fighter.js', () => ({
  drawFighter: (_painter, { fighter }) => drawn.push(fighter.kind),
}));
vi.mock('../../../src/render/fighters/hero-sheets.js', () => ({ heroSheetFor: () => ({}) }));
vi.mock('../../../src/render/fighters/trail.js', () => ({ drawTrail: () => {} }));
vi.mock('../../../src/render/fighters/boss-ultimate.js', () => ({
  isBossUltimate: ({ kind }) => kind === 'krut',
  dimForBossUltimate: () => drawn.push('dim'),
}));

const { drawAgain, drawFighters } = await import('../../../src/render/draw-fighters.js');
const { createPlayingGame } = await import('../../support/test-game.js');

function sceneWithKrut() {
  const game = createPlayingGame();
  const krut = { kind: 'krut', side: 'enemy', state: 'attack', x: 200, y: 184, facing: -1 };
  game.fighters = [krut];

  return { krut, scene: { game, view: {}, cameraX: 0 } };
}

describe('a boss who looses his ultimate in the dust', () => {
  beforeEach(() => {
    drawn.length = 0;
  });

  it('dims the world as he is drawn in his turn', () => {
    const { scene } = sceneWithKrut();

    drawFighters({}, scene);

    expect(drawn).toEqual(['dim', 'krut']);
  });

  it('does not dim it again as he is drawn once more over the dust', () => {
    const { krut, scene } = sceneWithKrut();

    drawAgain({}, scene, [krut]);

    expect(drawn).toEqual(['krut']);
  });
});
