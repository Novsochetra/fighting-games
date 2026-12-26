import { beforeEach, describe, expect, it } from 'vitest';
import { BOARD, CROUCH } from '../../../../src/data/gallop-boarding.js';
import { CLIMB } from '../../../../src/data/gallop-fight.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { sendAboard, haulAt, updateClimbers } from '../../../../src/sim/gallop/climbers.js';
import { updateBoarders } from '../../../../src/sim/gallop/boarders.js';
import { createGallopGame, raidersIn } from '../../../support/gallop-game.js';
import { runTicks } from '../../../support/test-game.js';

let game;
let raft;

beforeEach(() => {
  game = createGallopGame();
  [raft] = game.boats;
  game.stage.zoneIndex = game.gallop.index;
  sendAboard(game, 'diver');
});

const climb = (ticks, each = () => {}) => {
  for (let i = 0; i < ticks; i++) {
    updateClimbers(game, game.gallop, raft);
    each();
  }
};

describe('a diver on his way out of the lake', () => {
  it('is seen from the moment he breaks the water till he is on the deck', () => {
    expect(haulAt(CLIMB.bubbles - 1)).toBeNull();
    for (let time = CLIMB.bubbles; time < CLIMB.bubbles + CLIMB.hauls; time++) {
      expect(haulAt(time), `tick ${time}`).not.toBeNull();
    }
  });

  it('breaks the lake lying on it, takes hold of the edge, and pulls himself over it', () => {
    const way = Array.from({ length: CLIMB.hauls }, (_, i) => haulAt(CLIMB.bubbles + i));
    const frames = way.map(({ frame }) => frame);
    const onTheLake = way.filter(({ frame }) => frame < 2);

    expect(way[0].up).toBeLessThan(-20);
    onTheLake.forEach(({ up }) => expect(up).toBeLessThan(-10));
    expect(way.at(-1).up).toBe(0);
    expect(frames).toEqual([...frames].sort());
    expect(new Set(frames).size).toBe(LAKE_SPRITES.npClimb.frames);
  });

  it('presses the raft down as he takes hold of it, once', () => {
    let dips = 0;
    climb(CLIMB.bubbles + CLIMB.hauls - 1, () => {
      dips = Math.max(dips, game.gallop.dips.length);
    });

    expect(dips).toBe(1);
  });

  it('keeps his splash at the edge he comes up at, however the raft sails on', () => {
    climb(CLIMB.bubbles);
    const splash = game.summons.at(-1);
    raft.x += 40;
    climb(1);

    expect(splash.x).toBe(raft.x + CLIMB.along[0]);
  });

  it('hops in over the edge, gives as he lands, and is wet for a while', () => {
    climb(CLIMB.bubbles + CLIMB.hauls);
    const [diver] = raidersIn(game);
    expect(diver).toMatchObject({ kind: 'diver', airborne: true });
    expect(game.gallop.wet).toEqual([{ fighter: diver, time: 0 }]);

    Object.assign(diver, { airborne: false, y: raft.y, state: 'idle' });
    updateBoarders(game, raft);
    expect(diver.posed).toEqual(CROUCH.diver);
    for (let i = 0; i <= BOARD.lands; i++) {
      updateBoarders(game, raft);
    }

    expect(diver.posed).toBeNull();
    climb(CLIMB.wet);
    expect(game.gallop.wet).toEqual([]);
  });

  it('comes to stand on the deck by himself', () => {
    runTicks(game, CLIMB.bubbles + CLIMB.hauls + 50);
    const [diver] = raidersIn(game);

    expect(diver.airborne).toBe(false);
    expect(diver.y).toBe(raft.y);
  });
});
