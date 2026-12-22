import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { pinUnder } from '../../../src/sim/bosses/pinned.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { strikeRoad } from '../../../src/sim/hazards/road-props.js';
import { knockProp } from '../../../src/sim/hazards/timber-props.js';
import { createTopples } from '../../../src/sim/hazards/topples.js';
import { WAKES_AFTER, arriveOnTerrace, standOff } from '../../support/lion-terrace.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

beforeEach(() => {
  Math.random = seededRandom(5);
});
afterEach(() => {
  Math.random = originalRandom;
});

// the Roarer at the left end roars at the hero, a pier standing between them or not
function roarAt(scene, { heroAt = 192, jump = null, ticks = 130 } = {}) {
  const { game, lead, at } = scene;
  Object.assign(lead, { x: at(60), facing: 1 });
  Object.assign(game.player, { x: at(heroAt), hp: game.player.maxHp, state: 'idle' });
  startMove(game, lead, 'lionRoar');
  const states = new Set();
  for (let tick = 0; tick < ticks; tick++) {
    if (tick === jump) {
      press(game, 'jump');
    }

    runTicks(game, 1);
    states.add(game.player.state);
  }

  return { damage: game.player.maxHp - game.player.hp, states };
}

const pierAt = (scene, offset) =>
  createTopples([
    {
      x: scene.at(offset),
      y: scene.lead.y,
      length: 70,
      look: 'terracePier',
      deck: null,
      direction: 1,
      zone: scene.game.stage.zoneIndex,
      shores: [{ x: scene.at(offset + 16), y: scene.lead.y }],
    },
  ]);

describe("the Roarer's wave", () => {
  it('staggers a hero standing in its way, and does not throw him', () => {
    const { damage, states } = roarAt(standOff({ twinAt: 330 }));

    expect(damage).toBe(8);
    expect(states).toContain('hurt');
    expect(states).not.toContain('juggle');
  });

  it('runs on under a hero who jumps it', () => {
    const { damage } = roarAt(standOff({ twinAt: 330 }), { jump: 58 });
    expect(damage).toBe(0);
  });

  it('dies at a standing pier, which holds for the first roar and falls to the next', () => {
    const scene = standOff({ twinAt: 330 });
    const { game } = scene;
    game.topples = pierAt(scene, 120);

    expect(roarAt(scene, { heroAt: 260 }).damage).toBe(0);
    expect(game.topples[0].state).toBe('standing');
    expect(roarAt(scene, { heroAt: 300 }).damage).toBe(0);
    expect(game.topples[0].state).toBe('down');
  });
});

describe('a pier brought down', () => {
  it('is not wasted on the lions asleep: its shore holds two seconds from their waking', () => {
    const { game, at } = arriveOnTerrace();
    const pier = game.topples.find((topple) => topple.forBoss);
    const swing = { x: at(100), y: pier.y - 30, width: 30, height: 20 };
    strikeRoad(game, swing, 1);

    expect(pier.state).toBe('standing');

    runTicks(game, WAKES_AFTER + 10);
    strikeRoad(game, swing, 1);

    expect(pier.state).toBe('standing');

    runTicks(game, 110);
    strikeRoad(game, swing, 1);

    expect(pier.state).toBe('giving');
  });

  it('pins the lion under it, dazed and open, for a few seconds, and then it fights on', () => {
    const { game, lead, at } = standOff();
    const { hp } = lead;
    lead.x = at(150);
    game.timberProps = [{ x: at(150), floor: lead.y, state: 'standing' }];
    knockProp(game, game.timberProps[0]);
    runTicks(game, 40);

    expect(lead.hp).toBeLessThan(hp);
    expect(lead.move).toMatchObject({ id: 'lionStunned', exposed: true });

    runTicks(game, 200);

    expect(lead.move?.id).not.toBe('lionStunned');
    expect(lead.state).not.toBe('ko');
  });

  it('does nothing to one that is stone', () => {
    const { game, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    pinUnder(game, twin);

    expect(twin.move.id).toBe('lionAsleep');
  });

  it('drops one that was leaping back onto the floor', () => {
    const { game, lead } = standOff();
    const floor = lead.y;
    Object.assign(lead, { y: floor - 40, airborne: true, vx: 4 });
    pinUnder(game, lead);
    runTicks(game, 40);

    expect(lead.y).toBe(floor);
    expect(lead.move.id).toBe('lionStunned');
  });
});
