import { beforeEach, describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../../src/data/boats.js';
import { VAULT } from '../../../../src/data/gallop-boarding.js';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { launchRaiderBoat } from '../../../../src/sim/hazards/raider-boat-launch.js';
import { createGallopGame, raidersIn } from '../../../support/gallop-game.js';
import { runTicks } from '../../../support/test-game.js';

let game;
let raft;

beforeEach(() => {
  game = createGallopGame();
  [raft] = game.boats;
  raft.x += 300;
  raft.roofs[0].x += 300;
  Object.assign(game.player, { x: raft.x + 40, y: raft.y });
  game.stage.zoneIndex = game.gallop.index;
  game.camera.x = raft.x - 76;
  ['poler', 'oarsman', 'poler'].forEach((kind) => launchRaiderBoat(game, { kind, side: -1 }));
});

function ride(ticks, each) {
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
    each?.(raidersIn(game));
  }
}

const boat = () => game.boats.find(({ raiders }) => raiders);

describe('the first poler of a crew astern', () => {
  it('goes over the hero on his pole while the raft is still coming on, and lands by the thatch', () => {
    const [vaulter] = raidersIn(game);
    const flight = [];
    let landed = null;
    ride(400, () => {
      if (vaulter.boards?.vaults && vaulter.airborne) {
        flight.push({ y: vaulter.y, posed: vaulter.posed, racing: boat()?.state });
      } else if (flight.length && !landed) {
        landed = { along: vaulter.x - raft.x, y: vaulter.y };
      }
    });

    expect(flight.length).toBeGreaterThan(30);
    expect(flight[0].racing).toBe('racing');
    expect(raft.y - Math.min(...flight.map(({ y }) => y))).toBeGreaterThan(54);
    expect(new Set(flight.map(({ posed }) => posed.join())).size).toBe(VAULT.frames.length);
    expect(landed.y).toBe(raft.y);
    expect(landed.along).toBeGreaterThan(70);
    expect(landed.along).toBeLessThan(raft.roofs[0].x - raft.x);
  });

  it('leaves the other two to hold the stern', () => {
    let most = 0;
    ride(400, (raiders) => {
      most = Math.max(most, raiders.filter(({ boards }) => boards?.vaults).length);
    });

    expect(most).toBe(1);
  });

  it('has every pose of it on his sheet', () => {
    const { frames } = ENEMY_SPRITES.poler.strips.vault;

    expect(Math.max(...VAULT.frames)).toBeLessThan(frames);
  });
});

describe('the buffalo of a crew astern', () => {
  it('is seen to draw them for a second before it is let go', () => {
    const { lead } = BOAT_KINDS.npBuffaloRaft.puller;
    let seen = 0;
    ride(400, () => {
      const one = boat();
      if (one && !one.freed && one.x + one.width + lead > game.camera.x + 20) {
        seen += 1;
      }
    });

    expect(seen).toBeGreaterThan(60);
  });
});
