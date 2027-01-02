import { describe, expect, it } from 'vitest';
import { BRIDGE_BOAT_KINDS } from '../../../src/data/bridge-boats.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { crewsAfloat } from '../../../src/sim/hazards/bridge-boats.js';
import { pendingAmbushes, startAmbush } from '../../../src/sim/stage/ambush.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { routeGame } from '../../support/route-walker.js';
import { stand } from '../../support/ride-game.js';
import { runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const bridge = mission.zones.findIndex((zone) => zone.scene === 'bridge');
const wave = mission.zones[bridge].waves.find(({ ambush }) => ambush === 'berth');

const raiders = (game) => game.fighters.filter(({ side }) => side === 'enemy');

function boatsComing(kinds = wave.kinds) {
  const { game } = routeGame('phnomBanan', bridge);
  stand(game, game.player, wave.at);
  Object.assign(game.player, { invincible: 1e6 });
  game.camera.x = wave.at - 160;
  kinds.forEach((kind, slot) =>
    startAmbush(game, { kind, slot, side: 1, ambush: wave.ambush, spots: wave.spots }),
  );

  return game;
}

function runUntil(game, isDone, limit = 700) {
  for (let i = 0; i < limit && !isDone(); i++) {
    runTicks(game, 1);
  }

  return isDone();
}

describe("the raiders' boats under the bridge", () => {
  it('take two men each, one boat from ahead of the hero and one from behind him', () => {
    const game = boatsComing();
    const [ahead, behind] = game.bridgeBoats;

    expect(game.bridgeBoats).toHaveLength(2);
    expect([ahead.crew.length, behind.crew.length]).toEqual([2, 2]);
    expect(ahead.x).toBeGreaterThan(game.player.x);
    expect(behind.x).toBeLessThan(game.player.x);
  });

  it('count as raiders of the wave until every man of them is up on the bridge', () => {
    const game = boatsComing();
    expect(pendingAmbushes(game)).toBe(4);

    expect(runUntil(game, () => crewsAfloat(game) === 0)).toBe(true);
    expect(raiders(game)).toHaveLength(4);
  });

  it('are moored where the wave says, over open river, before a man leaves them', () => {
    const game = boatsComing();
    const moored = () => game.bridgeBoats.every(({ state }) => state === 'docked');

    expect(runUntil(game, moored)).toBe(true);
    expect(game.bridgeBoats.map(({ x }) => x)).toEqual(wave.spots);
    expect(raiders(game)).toHaveLength(0);
  });

  it('land every man on the low span, never in the river', () => {
    const game = boatsComing();
    runUntil(game, () => crewsAfloat(game) === 0);
    runUntil(game, () => raiders(game).every(({ airborne }) => !airborne));

    for (const raider of raiders(game)) {
      expect(raider.state).not.toBe('ko');
      expect(raider.y).toBeLessThanOrEqual(groundAt(game.terrain, raider.x));
      expect(raider.y).toBeLessThan(BRIDGE_BOAT_KINDS.pbRaiders.deckY);
    }
  });

  it('go off empty the way they came', () => {
    const game = boatsComing();

    expect(runUntil(game, () => game.bridgeBoats.length === 0, 1200)).toBe(true);
  });

  it('walk in whoever finds no seat', () => {
    const game = boatsComing([...wave.kinds, 'grunt']);

    expect(raiders(game)).toHaveLength(1);
  });
});
