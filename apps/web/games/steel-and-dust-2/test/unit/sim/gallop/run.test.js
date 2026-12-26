import { describe, expect, it } from 'vitest';
import { GALLOP_BEATS, GALLOP_PACE } from '../../../../src/data/gallop-run.js';
import { createRun, isDrawn, updateRun } from '../../../../src/sim/gallop/run.js';
import { bobOf } from '../../../../src/sim/gallop/bob.js';

const lake = { from: 1000, to: 2400 };
const WIDTH = 192;

function scene({ mode = 'pulling', arena = null, foes = 0, waveIndex = 0 } = {}) {
  const gallop = {
    index: 1,
    lake,
    beats: GALLOP_BEATS,
    run: createRun(GALLOP_BEATS),
    horse: { mode },
  };
  const raft = { x: lake.from, width: WIDTH, sailing: true, mooring: lake.to - WIDTH };
  const fighters = Array.from({ length: foes }, () => ({ side: 'enemy', hp: 1, state: 'idle' }));
  const game = {
    arena,
    fighters,
    projectiles: [],
    covers: [],
    stage: { zoneIndex: 1, waveIndex, spawnQueue: [] },
  };

  return { gallop, raft, game };
}

function sail({ game, gallop, raft }, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateRun(game, gallop, raft);
    raft.x += gallop.run.step;
  }
}

describe('a run at a gallop', () => {
  it('waits for the horse, however long a hero stands aboard', () => {
    const early = scene({ mode: 'rearing' });
    sail(early, 200);

    expect(isDrawn(early.gallop, early.raft)).toBe(false);
    expect(early.raft.x).toBe(lake.from);
  });

  it('comes up to its pace little by little', () => {
    const start = scene();
    sail(start, 10);
    expect(start.gallop.run.speed).toBeCloseTo(10 * GALLOP_PACE.gain);

    sail(start, 100);
    expect(start.gallop.run.speed).toBe(GALLOP_PACE.full);
  });

  it('holds its place on the lake while the scenery runs on, until its wave is beaten', () => {
    const held = scene({ arena: { left: 0, right: 3000 }, foes: 3 });
    sail(held, 400);
    const { run } = held.gallop;

    expect(held.raft.x).toBe(lake.from + GALLOP_BEATS[0].to);
    expect(run.beat).toBe(0);
    expect(run.way).toBeCloseTo(run.rush + GALLOP_BEATS[0].to);

    held.game.fighters = [];
    sail(held, 2);
    expect(run.beat).toBe(1);
    expect(run.marks[1].field).toBe(GALLOP_BEATS[1].field);
  });

  it('goes slower where the lotus grows, for as long as that beat lasts', () => {
    const quiet = scene();
    const beat = GALLOP_BEATS.findIndex(({ field }) => field === 'lotus');
    while (quiet.gallop.run.beat < beat) {
      sail(quiet, 1);
    }

    sail(quiet, 60);
    expect(quiet.gallop.run.speed).toBe(GALLOP_BEATS[beat].pace);

    sail(quiet, GALLOP_BEATS[beat].ticks);
    expect(quiet.gallop.run.beat).toBe(beat + 1);
  });

  it('glides in to its mooring and stops there', () => {
    const whole = scene();
    sail(whole, 3000);

    expect(whole.raft.x).toBe(whole.raft.mooring);
    expect(whole.gallop.run.step).toBe(0);
  });
});

describe('the swell under a raft', () => {
  const lifted = (tickCount, speed) => bobOf({ tickCount }, { run: { speed }, dips: [] });

  it('lifts it by half pixels only, and leaves one at rest alone', () => {
    const lifts = Array.from({ length: 300 }, (_, tickCount) => lifted(tickCount, 2));

    expect(lifts.every((lift) => Number.isInteger(lift * 2) && Math.abs(lift) <= 1.5)).toBe(true);
    expect(new Set(lifts).size).toBeGreaterThan(2);
    expect(lifted(40, 0)).toBe(0);
  });
});
