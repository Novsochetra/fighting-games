import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../../src/config.js';
import { EGRETS, FALSE_NAGA, PASSERS, SANDBAR } from '../../../../../src/data/gallop-passers.js';
import { LAKE_SPRITES } from '../../../../../src/data/lake-sprites.js';
import { GALLOP_VIEW, STRANDED } from '../../../../../src/data/gallop-run.js';
import { egretAt } from '../../../../../src/render/scene/gallop/egrets.js';
import { passersIn } from '../../../../../src/render/scene/gallop/passers.js';
import { deepOf, falseNagaX, floorShown } from '../../../../../src/render/scene/gallop/swimmers.js';
import { gallopParts } from '../../../../support/gallop-game.js';

const marks = [
  { way: 0, field: 'forest' },
  { way: 900, field: 'bar' },
  { way: 1500, field: 'bar' },
  { way: 2000, field: 'lotus' },
];

function shownAt(way, { hold = 300 } = {}) {
  const { gallop, raft } = gallopParts({ run: { way, marks } });
  raft.x += hold;
  const view = { from: raft.x - 120, to: raft.x + 400 };

  return { gallop, raft, view, passers: passersIn(gallop, raft, view) };
}

describe('what goes by in the water', () => {
  it('falls back by as much as the raft has gone, each keeping its kind', () => {
    let seen = 0;

    for (let way = 200; way < 1900; way += 90) {
      const [before, after] = [shownAt(way), shownAt(way + 20)];
      const kept = before.passers.filter(({ x }) => x - 20 >= after.view.from);
      seen += kept.length;

      for (const { name, x } of kept) {
        const now = after.passers.filter((passer) => passer.name === name);

        expect(
          now.some((passer) => Math.abs(passer.x - (x - 20)) <= 1),
          name,
        ).toBe(true);
      }
    }

    expect(seen).toBeGreaterThan(10);
  });

  it('never has two of a kind side by side', () => {
    for (let way = 600; way < 1800; way += 150) {
      const inTurn = shownAt(way).passers.sort((first, second) => first.x - second.x);

      inTurn.slice(1).forEach(({ name, x }, i) => {
        expect(name === inTurn[i].name && x - inTurn[i].x < PASSERS.every * 4, name).toBe(false);
      });
    }
  });

  it('changes field out of sight, never on the screen', () => {
    const { passers, raft } = shownAt(2000 + 10);
    const lotus = passers.filter(({ name }) => name.startsWith('lotus'));

    lotus.forEach(({ x }) => expect(x).toBeGreaterThan(raft.x + PASSERS.seen - 60));
  });

  it('leaves the water clear where the stranded and the sandbar are', () => {
    const { ahead } = STRANDED[0];
    const { passers, raft, gallop } = shownAt(900 + ahead - 150);
    const person = raft.x + 900 + ahead - gallop.run.way;

    passers.forEach(({ x }) => expect(Math.abs(x - person)).toBeGreaterThan(50));
  });

  it('stands nothing on the banks', () => {
    const { gallop } = shownAt(0);
    const raft = { x: gallop.lake.from };
    const whole = passersIn(gallop, raft, { from: 0, to: 9000 });

    whole.forEach(({ x }) => {
      expect(x).toBeGreaterThan(gallop.lake.from);
      expect(x).toBeLessThan(gallop.lake.to);
    });
  });
});

describe('the egrets on the sandbar', () => {
  const [bird] = EGRETS.birds;
  const due = EGRETS.bolts + bird[0];

  it('stand, crouch as he comes, and go up, higher and higher', () => {
    const at = (gap) => egretAt(bird, { gap, x: 500, i: 0 });

    expect(at(due + 100).frame).toBe(0);
    expect(at(due + 5).frame).toBe(1);
    expect(at(due - 5).frame).toBeGreaterThan(1);
    expect(at(due - 200).y).toBeLessThan(at(due - 60).y);
    expect(at(due - 60).y).toBeLessThan(SANDBAR.y - 14);
    expect(at(due - 2000)).toBeNull();
  });
});

describe('what swims by', () => {
  const shapeAt = (share) =>
    falseNagaX(
      gallopParts({ run: { way: 2000 + FALSE_NAGA.after + FALSE_NAGA.over * share, marks } })
        .gallop,
    );

  it('is the dark shape, once, met ahead of the horse and lost astern under the raft', () => {
    expect(shapeAt(-0.5)).toBeNull();
    for (const [share, along] of FALSE_NAGA.way) {
      expect(shapeAt(share)).toBeCloseTo(along);
    }

    expect(shapeAt(1.02)).toBeNull();
  });

  it('swims over the deep: the floor is gone while it passes, and there before and after', () => {
    const at = (share) =>
      gallopParts({ run: { way: 2000 + FALSE_NAGA.after + FALSE_NAGA.over * share, marks } });

    expect([-0.5, 0.5, 1.5].map((share) => deepOf(at(share).gallop))).toEqual([0, 1, 0]);
    expect(floorShown(at(1.5))).toBe(1);
    expect(floorShown(at(0.5))).toBeLessThan(0.2);
    expect(floorShown({ gallop: null })).toBe(1);
  });

  it('comes in and goes out off the screen, and keeps in the open water before the bow meanwhile', () => {
    const { raft } = gallopParts();
    const { frameWidth, density } = LAKE_SPRITES.npFalseNaga;
    const reach = frameWidth / density / 2;
    const before = (share) => shapeAt(share) - reach > raft.width - 12;

    expect(shapeAt(0) - reach).toBeGreaterThan(VIEW_WIDTH - GALLOP_VIEW.stern);
    expect(shapeAt(1) + reach).toBeLessThan(-GALLOP_VIEW.stern);
    expect([0.25, 0.4, 0.6].every(before)).toBe(true);
  });
});
