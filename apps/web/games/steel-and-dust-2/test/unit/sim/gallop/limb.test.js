import { beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { LIMB, PERCHED } from '../../../../src/data/gallop-fight.js';
import { GALLOP_VIEW } from '../../../../src/data/gallop-run.js';
import { STONE_HIT } from '../../../../src/data/towers.js';
import { inItsWay, updateLimb } from '../../../../src/sim/gallop/limb.js';
import { updatePerched } from '../../../../src/sim/gallop/perched.js';
import { createGallopGame } from '../../../support/gallop-game.js';

const PACE = 2;
let game;
let gallop;
let raft;

beforeEach(() => {
  game = createGallopGame();
  ({ gallop } = game);
  [raft] = game.boats;
  Object.assign(game.stage, { zoneIndex: gallop.index, waveIndex: LIMB.wave });
});

const rideOn = (ticks, each = () => {}) => {
  for (let i = 0; i < ticks; i++) {
    updateLimb(game, gallop, { raft, passed: PACE });
    updatePerched(game, gallop, raft);
    each();
  }
};

const foe = (extra) => ({ ...{ side: 'enemy', state: 'walk', x: 0, y: 0 }, ...extra });

describe('the drowned tree over the raft', () => {
  it('comes in the last wave only, after its while', () => {
    game.stage.waveIndex = LIMB.wave - 1;
    game.fighters.push(foe());
    rideOn(LIMB.first + 5);
    expect(gallop.limb).toBeNull();

    game.stage.waveIndex = LIMB.wave;
    rideOn(LIMB.first);
    expect(gallop.limb.x).toBe(raft.x + LIMB.from);
  });

  it('comes once, however long the raiders of its wave stand', () => {
    game.player.x = raft.x + 130;
    game.fighters.push(foe());
    rideOn(LIMB.first);
    expect(gallop.limb).not.toBeNull();

    rideOn(400);
    let seen = 0;
    rideOn(LIMB.first * 3, () => {
      seen += gallop.limb ? 1 : 0;
    });
    expect(seen).toBe(0);
  });

  it('stands in the lake, so it goes by as the scenery does, and is cried as its limb comes into the picture', () => {
    gallop.limb = { x: raft.x + LIMB.from, struck: new Set(), warned: false, since: 0 };
    game.player.x = raft.x + 130;
    let cried = null;
    const listen = () => {
      cried ??= gallop.limb?.warned ? gallop.limb.x : null;
    };
    rideOn(20, listen);
    expect(gallop.limb.x).toBe(raft.x + LIMB.from - 20 * PACE);

    rideOn(120, listen);
    const [roof] = raft.roofs;
    // a second to get under, at the pace of a gallop
    expect(cried - (roof.x + roof.width)).toBeGreaterThan(110);
    expect(cried).toBeLessThan(raft.x - GALLOP_VIEW.stern + VIEW_WIDTH);
  });

  it('strikes the thatch with its limb and the open deck with its twigs, and spares who is under', () => {
    const [roof] = raft.roofs;
    const up = foe({ x: roof.x + 20, y: roof.y });
    const under = foe({ x: roof.x + 20, y: raft.y });
    const open = foe({ x: roof.x - 40, y: raft.y });
    const over = (one, along) => ({ x: one.x - along });
    const [near, past] = LIMB.deck;

    expect(inItsWay(raft, over(up, 30), up)).toBe(true);
    expect(inItsWay(raft, over(up, LIMB.roof[1] + 1), up)).toBe(false);
    expect(inItsWay(raft, over(under, near + 14), under)).toBe(false);
    expect(inItsWay(raft, over(open, near + 14), open)).toBe(true);
    expect(inItsWay(raft, over(open, past + 4), open)).toBe(false);
  });

  it('spares who stands behind the jars at the stern, so nobody is swept off it', () => {
    const astern = foe({ x: raft.x + LIMB.stern - 4, y: raft.y });

    expect(inItsWay(raft, { x: astern.x - LIMB.deck[0] - 14 }, astern)).toBe(false);
  });

  it('strikes each only once as it goes by', () => {
    const { player } = game;
    const { hp } = player;
    Object.assign(player, { x: raft.x + 60, y: raft.y });
    gallop.limb = { x: raft.x + LIMB.from, struck: new Set(), warned: false, since: 0 };
    rideOn(400);

    expect(gallop.limb).toBeNull();
    expect(player.hp).toBeLessThan(hp);
    expect(hp - player.hp).toBeLessThan(STONE_HIT.hero.damage);
  });
});

describe('the two who come on it', () => {
  it('let themselves down as it goes over: one on the thatch, one on the open deck past it', () => {
    gallop.perched = PERCHED.kinds.map((kind, i) => ({
      ...{ kind, along: PERCHED.seats[i][0], up: PERCHED.seats[i][1], drop: PERCHED.drops[i] },
    }));
    const [roof] = raft.roofs;
    const landed = [];
    const under = [];
    rideOn(240, () => {
      for (const one of game.fighters.filter(({ side }) => side === 'enemy')) {
        if (!landed.includes(one)) {
          landed.push(one);
          expect(one.y).toBeLessThan(roof.y);
          expect(one.airborne).toBe(true);
          expect(one.x).toBeGreaterThan(raft.x);
          under.push(one.x > roof.x && one.x < roof.x + roof.width ? 'thatch' : 'deck');
        }
      }
    });

    expect(landed.map(({ kind }) => kind).sort()).toEqual([...PERCHED.kinds].sort());
    expect(under).toEqual(['thatch', 'deck']);
    expect(gallop.perched).toEqual([]);
  });
});
