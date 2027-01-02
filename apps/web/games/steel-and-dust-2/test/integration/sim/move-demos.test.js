import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { basicDemosOf } from '../../../src/data/move-demos/basics.js';
import { DEMO_HEROES, demosOf, pickDemo } from '../../../src/data/move-demos/index.js';
import { moveDemosOf } from '../../../src/data/move-demos/moves.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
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
const BEFORE_FIRST_KEY = 40;
const NOT_BLOWS = new Set(['runRight', 'runLeft', 'jump', 'leap', 'follow', 'dash', 'ult']);
// he bounces off the raider the moment a dive lands, so it never shows as a blow that has landed, and
// the heavy before the falling technique only opens it up, high over the raider
const LANDS_UNSEEN = { AS: ['AK'], ADK: ['ADK'], dive: ['ADK'] };
// the heroes who bounce off the raider with their falling technique too, or dive in a combo
const OWN_UNSEEN = {
  moss: { AS: ['AK', 'AS'] },
  antler: { AS: ['AK', 'AS'], sky: ['AS'] },
  ember: { AS: ['AK', 'AS'], sky: ['AS'], ring: ['ADK'] },
  bokator: { AS: ['AK', 'AS'] },
  breakspin: { AS: ['AK', 'AS'] },
  bluetiger: { AS: ['AK', 'AS'], comet: ['AS'] },
};

const demos = DEMO_HEROES.flatMap(({ id }) => [
  ...demosOf(id).map((demo) => [id, `combo ${demo.id}`, demo]),
  ...basicDemosOf(id).map((demo) => [id, `button ${demo.id}`, demo]),
  ...moveDemosOf(id).map((demo) => [id, `move ${demo.id}`, demo]),
]);

const missedAnyway = (heroId, { id }) => OWN_UNSEEN[heroId]?.[id] ?? LANDS_UNSEEN[id] ?? [];

const demoOf = (heroId, demoId) => pickDemo(demosOf(heroId), demoId);

function openDemo(heroId, demo, { missionIndex = missionAtPlace(1).index, aim = false } = {}) {
  const { settings, device } = createPlayingGame();

  return createDemoPlayer(
    createDemoGame({ settings: { ...settings, aim }, device, missionIndex }, { heroId, demo }),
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

function missedBlows({ steps }, landed) {
  return steps.filter((step) => !NOT_BLOWS.has(step) && !landed.has(step));
}

// only the demo's own fighters: a road's sentries come onto it later
function spotsAtFirstKey(heroId, demo, missionIndex) {
  const { game, tick } = openDemo(heroId, demo, { missionIndex });
  const fighters = [...game.fighters];
  const from = MISSIONS[game.missionIndex].demoFrom ?? 0;
  for (let i = 0; i < BEFORE_FIRST_KEY; i++) {
    tick();
  }

  return fighters.map(({ x }) => x - from);
}

const terracesOf = ({ platforms }) => platforms.filter(({ bare }) => bare).map(({ x }) => x);

const PLACES = RELEASED.map((_, i) => i + 1);

describe('move demos in the fight itself', () => {
  beforeAll(() => openReleasedRoad());
  afterAll(() => openWholeRoad());

  it.each(demos)('plays %s: %s to its end, and every blow lands', (heroId, _, demo) => {
    const player = openDemo(heroId, demo);
    const { landed, order, hits } = playOnce(player);

    expect(order).toEqual(demo.steps);
    expect(missedBlows(demo, landed)).toEqual(missedAnyway(heroId, demo));
    expect(hits > 0).toBe(player.game.fighters.length > 1);
    expect(player.game.arena).toBeNull();
  });

  it.each(demosOf('moss'))(
    "reaches every raider with Moss's thorns in $id, with auto-aim off and on",
    (demo) => {
      for (const aim of [false, true]) {
        const player = openDemo('moss', demo, { aim });
        const raiders = player.game.fighters.filter(({ side }) => side === 'enemy');
        playOnce(player);

        expect(
          raiders.filter(({ hp, maxHp }) => hp === maxHp),
          `auto-aim ${aim}`,
        ).toEqual([]);
      }
    },
  );

  it.each(PLACES)('lands every blow of every hero on the road of mission %i', (place) => {
    const { index: missionIndex } = missionAtPlace(place);
    const played = demos.map(([heroId, title, demo]) => {
      const { landed, order } = playOnce(openDemo(heroId, demo, { missionIndex }));

      return { heroId, title, order, missed: missedBlows(demo, landed) };
    });

    expect(played).toEqual(
      demos.map(([heroId, title, demo]) => ({
        heroId,
        title,
        order: demo.steps,
        missed: missedAnyway(heroId, demo),
      })),
    );
  });

  // a road's own rule of how far apart its raiders stand (`raidersApart`) once moved them off their spots
  it.each(PLACES.slice(1))('stands everyone on mission %i where mission 1 does', (place) => {
    const { index } = missionAtPlace(place);
    const moved = demos.filter(
      ([heroId, , demo]) =>
        String(spotsAtFirstKey(heroId, demo, index)) !== String(spotsAtFirstKey(heroId, demo)),
    );

    expect(moved.map(([heroId, title]) => `${heroId} ${title}`)).toEqual([]);
  });

  // a boy and a shrine stand on the terrace behind the start of mission 6
  it.each(PLACES)('draws the road of mission %i whole while its fight runs', (place) => {
    const { index: missionIndex } = missionAtPlace(place);
    const player = openDemo('thundermaster', demoOf('thundermaster', 'falling'), { missionIndex });
    const drawn = player.game.terrain;
    playOnce(player);

    expect(player.game.terrain).toBe(drawn);
    expect(terracesOf(drawn)).toEqual(terracesOf(MISSIONS[missionIndex].terrain));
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
