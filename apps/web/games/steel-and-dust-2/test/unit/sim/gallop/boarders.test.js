import { beforeEach, describe, expect, it } from 'vitest';
import { BOARD, CROUCH, RIDING } from '../../../../src/data/gallop-boarding.js';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { enemyAnimation } from '../../../../src/sim/enemy-animation.js';
import { updateBoarders } from '../../../../src/sim/gallop/boarders.js';
import { leapAboard } from '../../../../src/sim/gallop/leaps-aboard.js';
import { GRAVITY } from '../../../../src/sim/fighters/physics.js';

const raft = {
  ...{ x: 1000, y: 184, width: 192 },
  roofs: [{ x: 1100, y: 140, width: 62 }],
};
let game;
let boat;
let raider;

beforeEach(() => {
  raider = { kind: 'poler', side: 'enemy', state: 'walk', x: 985, y: 178, vx: 0, vy: 0 };
  boat = { kind: 'npLogRaft', raiders: [raider], state: 'racing', x: 905, y: 178, width: 90 };
  game = {
    ...{ boats: [boat], fighters: [raider], tickCount: 0, io: { sfx: () => {} } },
    gallop: { prints: [] },
  };
});

// the raider's own step, as physics gives it: up, over and down onto whichever deck is under him
function fall() {
  if (!raider.airborne) {
    return;
  }

  raider.x += raider.vx;
  raider.vy += GRAVITY;
  const next = raider.y + raider.vy;
  const deck = [178, 184].find((y) => raider.vy > 0 && raider.y <= y && next >= y);
  raider.y = deck ?? next;
  Object.assign(raider, deck && { airborne: false, state: 'idle', vx: 0, vy: 0 });
}

function tick(count, each = () => {}) {
  for (let i = 0; i < count; i++) {
    game.tickCount += 1;
    updateBoarders(game, raft);
    fall();
    each();
  }
}

describe('raiders who come aboard before the bow', () => {
  it('come down on the open deck there, in full view, never under the thatch', () => {
    const [roof] = raft.roofs;
    for (const x of [1172, 1190, 1215]) {
      const { vx, vy } = leapAboard(raft, { ...raider, x });
      const lands = x + (vx * -2 * vy) / GRAVITY;

      expect(lands).toBeGreaterThan(roof.x + roof.width);
      expect(lands).toBeLessThan(raft.x + raft.width);
    }
  });
});

describe('raiders on their way over the lake', () => {
  it('drive their raft or hold on, never stand ready to strike', () => {
    const poses = new Set();
    tick(80, () => {
      poses.add(raider.posed.join());
      expect(raider.rides).toBe(true);
    });

    expect(poses.size).toBe(new Set(RIDING.poler[1]).size);
  });

  it('leave a ring on the lake at each stroke of a blade, and never row with a blow', () => {
    raider.kind = 'prow';
    const [, frames, ticks] = RIDING.prow;
    tick(frames.length * ticks * 3 - 1);

    expect(game.gallop.prints).toHaveLength(3);
    // the paddle is swung up over his head in these
    expect(frames.filter((frame) => frame >= 1 && frame <= 4)).toEqual([]);
  });

  it('have every pose they ride and crouch in on their sheets', () => {
    for (const [kind, [strip, frames]] of Object.entries(RIDING)) {
      const { strips } = ENEMY_SPRITES[ENEMY_TYPES[kind === 'others' ? 'sling' : kind].sprite];
      expect(Math.max(...frames)).toBeLessThan(strips[strip].frames);
    }

    for (const [kind, [strip, frame]] of Object.entries(CROUCH)) {
      const { strips } = ENEMY_SPRITES[ENEMY_TYPES[kind === 'others' ? 'sling' : kind].sprite];
      expect(frame).toBeLessThan(strips[strip].frames);
    }
  });

  it('are drawn in the pose they hold', () => {
    const posed = { ...raider, posed: ['vault', 1], def: ENEMY_TYPES.poler };

    expect(enemyAnimation(posed, ENEMY_SPRITES[ENEMY_TYPES.poler.sprite])).toEqual(['vault', 1]);
  });
});

describe('raiders alongside', () => {
  beforeEach(() => {
    tick(1);
    boat.state = 'docked';
  });

  it('crouch, leap over the rail onto the deck and give as they land', () => {
    tick(BOARD.waits + 1);
    expect(raider.posed).toEqual(CROUCH.poler);
    expect(raider.airborne).toBeFalsy();

    tick(BOARD.crouches);
    expect(raider).toMatchObject({ airborne: true, rides: false, posed: null });
    const highest = [];
    tick(60, () => highest.push(raider.y));

    expect(Math.min(...highest)).toBeLessThan(178 - 20);
    expect(raider.y).toBe(raft.y);
    expect(raider.x).toBeGreaterThanOrEqual(raft.x + BOARD.inside);
    expect(raider.boards).toBeNull();
  });

  it('come one after another, the nearest first', () => {
    const second = { ...raider, x: 940 };
    boat.raiders.push(second);
    game.fighters.push(second);
    tick(BOARD.waits + BOARD.crouches + 1);

    expect(raider.rides).toBe(false);
    expect(second.rides).toBe(true);

    tick(BOARD.apart);
    expect(second.rides).toBe(false);
  });

  it('are let go at once when they are struck', () => {
    raider.state = 'hurt';
    tick(1);

    expect(raider).toMatchObject({ rides: false, posed: null });
  });
});
