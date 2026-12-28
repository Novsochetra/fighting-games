import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { heroById } from '../../../src/data/heroes.js';
import { basicDemosOf } from '../../../src/data/move-demos/basics.js';
import { DEMO_HEROES, demosOf, pickDemo } from '../../../src/data/move-demos/index.js';
import { moveDemosOf } from '../../../src/data/move-demos/moves.js';
import { WEAPON_IDS } from '../../../src/data/weapons/index.js';
import {
  missionAtPlace,
  openReleasedRoad,
  openWholeRoad,
  RELEASED,
} from '../../../src/data/missions/road.js';
import { createDemoGame } from '../../../src/sim/demo/demo-game.js';
import { createDemoPlayer } from '../../../src/sim/demo/demo-player.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const LONGEST = 1200;
const NOT_BLOWS = new Set(['runRight', 'runLeft', 'jump', 'leap', 'follow', 'dash', 'ult']);
// he bounces off the raider the moment these land, so they never show as a blow that has landed, and
// the kick before the falling elbow only opens it up, high over the raider
const LANDS_UNSEEN = { AS: ['AK', 'AS'], ADK: ['ADK'], dive: ['ADK'] };
// these weapons' heavy blows throw every raider out of the reach of the blow after them
const OUT_OF_REACH = { 'sword S2': ['S2'], 'spear S1': ['S1'], 'spear S2': ['K2'] };

const weaponsOf = (heroId) => {
  const { keepsWeapon, weapon } = heroById(heroId);

  return keepsWeapon ? [weapon] : WEAPON_IDS;
};

const demos = DEMO_HEROES.flatMap(({ id }) => [
  ...demosOf(id).map((demo) => [id, `combo ${demo.id}`, demo]),
  ...basicDemosOf(id).map((demo) => [id, `button ${demo.id}`, demo]),
  ...weaponsOf(id).flatMap((weapon) =>
    moveDemosOf(id, weapon).map((demo) => [id, `${weapon} ${demo.id}`, demo]),
  ),
]);

const demoOf = (heroId, demoId) => pickDemo(demosOf(heroId), demoId);

function openDemo(heroId, demo, missionIndex = missionAtPlace(1).index) {
  const { settings, device } = createPlayingGame();

  return createDemoPlayer(
    createDemoGame({ settings, device, missionIndex }, { heroId, demo }),
    demo,
  );
}

function playOnce(player) {
  const { game, demo } = player;
  const landed = new Set();
  const order = [];
  let hits = 0;

  for (let i = 0; i < LONGEST && player.rested === 0; i++) {
    const { step } = player;
    player.tick();
    hits = Math.max(hits, game.combo.count);
    if (player.step !== step) {
      order.push(demo.steps[step]);
    }

    if (game.player.state === 'attack' && game.player.hitConfirmed) {
      landed.add(game.player.move.id);
    }
  }

  return { landed, order, hits };
}

describe('move demos in the fight itself', () => {
  beforeAll(() => openReleasedRoad());
  afterAll(() => openWholeRoad());

  it.each(demos)('plays %s: %s to its end, and every blow lands', (heroId, label, demo) => {
    const player = openDemo(heroId, demo);
    const { landed, order, hits } = playOnce(player);
    const blows = demo.steps.filter((step) => !NOT_BLOWS.has(step));
    const missed = blows.filter((step) => !landed.has(step));

    expect(order).toEqual(demo.steps);
    expect(missed).toEqual(LANDS_UNSEEN[demo.id] ?? OUT_OF_REACH[label] ?? []);
    expect(hits > 0).toBe(player.game.fighters.length > 1);
    expect(player.game.arena).toBeNull();
  });

  it('plays on the road of every mission players have', () => {
    for (let place = 1; place <= RELEASED.length; place++) {
      const demo = demoOf('bokator', 'sky');
      const player = openDemo('bokator', demo, missionAtPlace(place).index);

      expect(playOnce(player).order, `mission ${place}`).toEqual(demo.steps);
    }
  });

  it('starts over by itself, with the ultimate ready again', () => {
    const player = openDemo('bokator', demoOf('bokator', 'ult'));
    playOnce(player);
    const spent = player.game.ultMeter;
    for (let i = 0; i < LONGEST && player.step > 0; i++) {
      player.tick();
    }

    expect(player.step).toBe(0);
    expect(player.game.ultMeter).toBeGreaterThan(spent);
    expect(playOnce(player).order).toEqual(['ult']);
  });

  it("leaves the player's own game as it was", () => {
    const game = createPlayingGame();
    runTicks(game, 60);
    const stateOf = () => JSON.stringify([game.player, game.score, game.settings, game.camera.x]);
    const before = stateOf();

    const demo = demoOf('bokator', 'ult');
    playOnce(createDemoPlayer(createDemoGame(game, { heroId: 'bokator', demo }), demo));

    expect(stateOf()).toBe(before);
  });
});
