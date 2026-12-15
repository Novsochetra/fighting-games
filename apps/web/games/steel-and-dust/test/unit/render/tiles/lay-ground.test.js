import { describe, expect, it } from 'vitest';
import { layGround } from '../../../../src/render/tiles/lay-ground.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const KIT = { name: 'kit', width: 128, height: 128 };
const BLOCK = { name: 'block', width: 32, height: 32 };
const CAP = { name: 'cap', width: 58, height: 8 };

function picturesDrawn(stretch, masses = []) {
  const drawn = new Set();
  const context = {
    drawImage: (image) => drawn.add(image.name),
    fillRect() {},
  };
  const terrain = buildTerrain({ ground: [] });

  layGround(context, { stretch: { from: 0, to: 384, ...stretch }, terrain, masses, shading: {} });

  return drawn;
}

describe('the ground of a stretch', () => {
  const mass = { from: 96, to: 128, top: 96, bottom: 128 };

  it('is laid, blocks and all, from the kit’s block tile when it has one', () => {
    expect([...picturesDrawn({ kit: KIT, block: BLOCK }, [mass])]).toEqual(['block']);
  });

  it('is laid from the kit’s own cells when it has none', () => {
    expect([...picturesDrawn({ kit: KIT, block: null }, [mass])]).toEqual(['kit']);
  });

  it('is topped with the kit’s cap when it has one', () => {
    expect([...picturesDrawn({ kit: KIT, block: BLOCK, cap: CAP }, [mass])]).toEqual([
      'cap',
      'block',
    ]);
  });
});
