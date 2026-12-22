import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { isConvoy } from '../../../src/sim/hazards/boat-motion.js';
import { isPosted } from '../../../src/sim/hazards/posts.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const PHNOM_DA = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const CANAL = PHNOM_DA.zones.findIndex((zone) => zone.scene === 'canal');
const LAKE = PHNOM_DA.terrain.water.find((span) => span.lake);
const LOOKOUTS = PHNOM_DA.zones[CANAL].posted;

const ferryOf = (game) => game.boats.find((boat) => isConvoy(boat));
const lookoutsOf = (game) => game.fighters.filter(({ post }) => post);

// the hero on the after deck, unhurt and striking nobody, as the ferry sails; whoever comes by boat is
// let go at once, and no log is launched, so that only the lookouts are seen
function rideWatching(ticks, watch) {
  const { game } = routeGame('phnomDa', CANAL);
  startAt(game, LAKE.from + 50, { onDeck: true });
  game.lakeRaid.clock = -Infinity;
  const ferry = ferryOf(game);
  const lookouts = new Set();

  for (let tick = 0; tick < ticks; tick++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp, x: ferry.x + 60 });
    runTicks(game, 1);
    lookoutsOf(game).forEach((raider) => lookouts.add(raider));
    game.fighters = game.fighters.filter(({ side, ...raider }) => side !== 'enemy' || raider.post);
    watch?.({ game, ferry, lookouts: [...lookouts] });
  }

  return { game, ferry, lookouts: [...lookouts] };
}

describe('the lookouts over the old canal', () => {
  beforeEach(() => {
    Math.random = seededRandom(404);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('stand on the jetty, the gate, the last boards and the mooring frame from the moment the canal is entered', () => {
    const { game, lookouts } = rideWatching(40);
    const { left } = PHNOM_DA.zones[CANAL];

    expect(lookouts.map(({ kind, x, y }) => [kind, x - left, y])).toEqual(
      LOOKOUTS.map(({ kind, at, rise }) => [kind, at, 184 - rise]),
    );
    expect(LOOKOUTS).toHaveLength(4);
    expect(lookoutsOf(game).every(isPosted)).toBe(true);
  });

  it('leap down onto the ferry, each as she comes by under him', { timeout: 30000 }, () => {
    const landed = new Map();
    rideWatching(1400, ({ ferry, lookouts }) => {
      for (const raider of lookouts) {
        const isDown = !raider.airborne && !isPosted(raider);
        if (isDown && !landed.has(raider)) {
          landed.set(raider, { x: raider.x, y: raider.y, deck: { ...ferry } });
        }
      }
    });

    expect([...landed.keys()].map(({ kind }) => kind)).toEqual(LOOKOUTS.map(({ kind }) => kind));
    for (const { x, y, deck } of landed.values()) {
      expect(x).toBeGreaterThan(deck.x);
      expect(x).toBeLessThan(deck.x + deck.width);
      expect([deck.y, ...deck.roofs.map((roof) => roof.y)]).toContain(y);
    }
  });

  it(
    'never hold back a wave: the last one comes with the far lookout still on his frame',
    { timeout: 30000 },
    () => {
      const boarded = new Set();
      const { game } = routeGame('phnomDa', CANAL);
      startAt(game, LAKE.from + 50, { onDeck: true });
      game.lakeRaid.clock = -Infinity;
      const ferry = ferryOf(game);
      let isWatched = false;

      for (let tick = 0; tick < 720; tick++) {
        Object.assign(game.player, { invincible: 99, hp: game.player.maxHp, x: ferry.x + 60 });
        runTicks(game, 1);
        const raiders = game.fighters.filter(({ side, post }) => side === 'enemy' && !post);
        raiders.forEach(({ kind }) => boarded.add(kind));
        isWatched = lookoutsOf(game).length === 1;
        game.fighters = game.fighters.filter((fighter) => !raiders.includes(fighter));
      }

      expect(isWatched).toBe(true);
      const due = [
        ...PHNOM_DA.zones[CANAL].waves.flatMap(({ kinds }) => kinds),
        ...LOOKOUTS.map(({ kind }) => kind),
      ];
      expect(boarded).toEqual(new Set(due));
    },
  );
});
