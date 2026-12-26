import { describe, expect, it } from 'vitest';
import { shareBesideBoss } from '../../../../src/render/scene/ambient/np-boss-room.js';

const DRY = {};
const FISH = { wet: true };
const bossAt = (x, pool = {}) => ({ boss: { x, y: 136, pool: { sunk: 0, swim: null, ...pool } } });
const seen = (boss, spot, mover = DRY, plane = 'road') =>
  shareBesideBoss({ game: boss, plane }, { y: 100, ...spot }, mover);

describe('the small life of the pools round the False Naga', () => {
  it('is out of the way where it stands, and as it was farther off and behind it', () => {
    expect(seen(bossAt(100), { x: 110 })).toBe(0);
    expect(seen(bossAt(100), { x: 160 })).toBe(1);
    expect(seen(bossAt(100), { x: 110 }, DRY, 'far')).toBe(1);
    expect(seen(bossAt(100), { x: 110, y: 20 })).toBe(1);
  });

  it('leaves the water to its long dark shape as it swims, and flies on over it', () => {
    const swims = bossAt(100, { sunk: 96, swim: { x: 100 } });

    expect(seen(swims, { x: 110, y: 180 }, FISH)).toBe(0);
    expect(seen(swims, { x: 200, y: 180 }, FISH)).toBe(1);
    expect(seen(swims, { x: 110 })).toBe(1);
  });

  it('comes back once it lies still, and is never less where no one lives in the pools', () => {
    const gone = bossAt(100);
    gone.boss.yielding = { phase: 'rest' };

    expect(seen(gone, { x: 100 })).toBe(1);
    expect(seen({ boss: { x: 100, y: 136 } }, { x: 100 })).toBe(1);
    expect(seen({ boss: null }, { x: 100 })).toBe(1);
  });
});
