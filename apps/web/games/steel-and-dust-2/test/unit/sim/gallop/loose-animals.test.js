import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../../src/data/boats.js';
import { driftLoose, freeAnimals, SLIP, turnOf } from '../../../../src/sim/gallop/loose-animals.js';

const FULL = 2;
const raft = { x: 1000, width: 192, y: 184 };
const raider = (extra) => ({
  kind: 'npBuffaloRaft',
  raiders: [],
  side: -1,
  width: 90,
  y: 178,
  target: raft,
  state: 'racing',
  ...extra,
});

const view = { camera: { x: 930 }, arena: null };

function swimFor(gallop, ticks) {
  for (let i = 0; i < ticks; i++) {
    driftLoose(view, gallop, FULL);
  }
}

describe("the raiders' buffalo", () => {
  it('draws its raft in, and is let go while there is still water before the deck', () => {
    const boat = raider({ x: raft.x - 90 - SLIP.gap });
    const [game, gallop] = [{ boats: [boat] }, { loose: [] }];
    freeAnimals(game, gallop);
    expect(gallop.loose).toEqual([]);

    boat.x += 1;
    freeAnimals(game, gallop);
    freeAnimals(game, gallop);

    const { lead } = BOAT_KINDS.npBuffaloRaft.puller;
    expect(gallop.loose).toEqual([expect.objectContaining({ x: boat.x + 90 + lead, facing: 1 })]);
    expect(gallop.loose[0].x).toBeLessThan(raft.x);
  });

  it('is let go when its raft breaks up on the way', () => {
    const gallop = { loose: [] };
    freeAnimals({ boats: [raider({ x: 600, state: 'sinking' })] }, gallop);

    expect(gallop.loose).toHaveLength(1);
  });

  it('turns about on a row further off, and the lake carries it astern at the pace of the ride', () => {
    const animal = { x: 960, y: 178, from: 178, facing: 1, time: 0 };
    const gallop = { loose: [animal], run: { step: 0 } };
    swimFor(gallop, SLIP.turns / 2);
    expect(turnOf(animal)).toBeCloseTo(0.5);
    expect(animal.x).toBeGreaterThan(925);

    swimFor(gallop, SLIP.turns / 2);
    expect(turnOf(animal)).toBe(1);
    expect(178 - animal.y).toBe(SLIP.rise);

    const { x } = animal;
    swimFor(gallop, 1);
    expect(x - animal.x).toBeCloseTo(FULL + SLIP.swim);
  });

  it('is off the screen within a second and a half', () => {
    const gallop = {
      loose: [{ x: 960, y: 178, from: 178, facing: 1, time: 0 }],
      run: { step: 0 },
    };
    swimFor(gallop, 90);

    expect(gallop.loose).toEqual([]);
  });
});
