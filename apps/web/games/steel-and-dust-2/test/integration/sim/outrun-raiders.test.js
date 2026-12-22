import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const PHNOM_DA = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const FLOODED = PHNOM_DA.zones.filter((zone) => zone.flood && !zone.boss && !zone.lake);
const VIEW = 384;
// all of a wave of four has come out of its queue by then
const CALLED = 150;
// the hero is set down at the far end at once; at his own pace a slinger takes 640 over the same road
const CATCH_UP = 190;

beforeEach(() => {
  Math.random = seededRandom(11);
});
afterEach(() => {
  Math.random = originalRandom;
});

function waveCalled(zone, waveIndex) {
  const game = createTestGame();
  selectMission(game, PHNOM_DA.index);
  startPlay(game);
  game.gateRun = null;
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');

  const { left, right, waves } = zone;
  Object.assign(game.stage, {
    zoneIndex: PHNOM_DA.zones.indexOf(zone),
    waveIndex: waveIndex - 1,
    waveDelay: 0,
    spawnQueue: [],
    roadFrom: left,
  });
  game.arena = { left, right };
  standAt(game, zone, waves[waveIndex].at);

  return game;
}

function standAt(game, { left, right }, x) {
  stand(game, game.player, x);
  game.camera.x = Math.max(left, Math.min(right - VIEW, x - 160));
}

const waitUnhurt = (game, ticks) => {
  for (let tick = 0; tick < ticks; tick++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);
  }
};

const stillOnTheWay = (game) =>
  game.fighters
    .filter((fighter) => fighter.side === 'enemy' && fighter.entering)
    .map((raider) => raider.kind);

describe('raiders the hero has run away from', () => {
  it.each(FLOODED.map((zone) => [zone.label, zone]))(
    'catch up with him at the far end of %s before he has to wait for them',
    (_, zone) => {
      zone.waves.forEach((wave, waveIndex) => {
        const game = waveCalled(zone, waveIndex);
        waitUnhurt(game, CALLED);

        standAt(game, zone, zone.right - 60);
        waitUnhurt(game, CATCH_UP);

        expect(stillOnTheWay(game), `wave ${waveIndex + 1}`).toEqual([]);
      });
    },
  );
});
