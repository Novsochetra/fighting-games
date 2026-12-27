import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PREAH_KHAN, openZone, walk, zoneOf } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const raidersOf = (game) =>
  game.fighters.filter(({ side, state }) => side === 'enemy' && state !== 'ko');

// the hero on the near bank, a step before the boat of this zone's lake
function onTheBank(scene, how) {
  const index = zoneOf(scene);
  const { game, zone } = openZone(index, how);
  const boat = game.boats.find((one) => one.convoy === index);
  Object.assign(game.player, { x: boat.x - 14, y: boat.y, facing: 1, airborne: false });
  Object.assign(game.player, { state: 'idle', entering: false });
  game.camera.x = zone.left;

  return { game, zone, boat };
}

// he walks aboard and stands his ground; every raider falls the moment he stands on the deck
function sail(game, boat, { ticks, seen = () => {} }) {
  walk(game, boat.x + 40);
  for (let i = 0; i < ticks && !boat.hasLanded; i++) {
    seen(raidersOf(game).map(({ kind }) => kind));
    game.player.hp = game.player.maxHp;
    game.fighters = game.fighters.filter(
      ({ side, aboard, airborne }) => side === 'player' || aboard || airborne,
    );
    runTicks(game, 1);
  }
}

describe('the two crossings on the road to Preah Khan', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('rides the elephant over the dry baray through every wave of it, and walks off at the wall', () => {
    const { game, zone, boat } = onTheBank('baray');
    let most = 0;
    sail(game, boat, { ticks: 4200, seen: (types) => (most = Math.max(most, types.length)) });

    expect(boat.kind).toBe('elephant');
    expect(boat.hasLanded).toBe(true);
    expect(most).toBeGreaterThanOrEqual(2);
    expect(walk(game, zone.right + 200)).toBeGreaterThanOrEqual(zone.right + 200);
    expect(game.stage.zoneIndex).toBe(zoneOf('wall'));
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('leaves the raft at its quay till he comes to it, then hauls him over alone', () => {
    const elephant = onTheBank('baray');
    sail(elephant.game, elephant.boat, { ticks: 300 });
    const raft = elephant.game.boats.find(({ kind }) => kind === 'ropeRaft');
    expect(raft.sailing ?? false).toBe(false);

    const { game, zone, boat } = onTheBank('moat');
    sail(game, boat, { ticks: 600 });

    expect(boat.hasLanded).toBe(true);
    expect(raidersOf(game)).toEqual([]);
    expect(walk(game, zone.right + 60)).toBeGreaterThanOrEqual(zone.right + 60);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('has the screen go along with the raft to the far quay and on, without a jump as it lands', () => {
    const { game, boat, zone } = onTheBank('moat');
    let last = game.camera.x;
    const steps = [];
    const note = () => {
      steps.push(game.camera.x - last);
      last = game.camera.x;
    };
    walk(game, boat.x + 40);
    while (!boat.hasLanded) {
      runTicks(game, 1);
      note();
    }

    for (let i = 0; i < 90; i++) {
      game.input.held.right = i > 20;
      runTicks(game, 1);
      note();
    }

    const crossing = steps.slice(60);
    expect(game.player.x).toBeGreaterThan(zone.right - 20);
    expect(Math.max(...crossing)).toBeLessThan(4);
    expect(Math.min(...crossing)).toBeGreaterThanOrEqual(0);
  });

  it('waits at the bank for a second hero', () => {
    const { game, boat } = onTheBank('moat', { partner: 'antler' });
    Object.assign(game.partner, { x: boat.x - 60, y: boat.y, airborne: false, state: 'idle' });
    const from = boat.x;
    walk(game, boat.x + 40);
    runTicks(game, 120);

    expect(boat.x).toBe(from);
    expect(PREAH_KHAN.zones[zoneOf('moat')].lake).toBe(true);
  });
});
