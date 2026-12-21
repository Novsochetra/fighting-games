import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { dropThrough } from '../../../src/sim/fighters/terrain-motion.js';
import { hop, riseOf, routeGame, startAt, step, walkTo } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { tap } from '../../support/test-game.js';

const originalRandom = Math.random;

// Ta Prohm's required routes, walked on the mission's own terrain with walk, jump and drop alone
describe('the routes of Ta Prohm', () => {
  beforeEach(() => {
    Math.random = seededRandom(15);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('crosses the Temple Yard: the gate tread, the trench, the terrace, onto the breaking floor', () => {
    const { game, at } = routeGame('taProhm', 0);
    startAt(game, at(10));

    expect(riseOf(walkTo(game, at(70)))).toBe(16);
    expect(riseOf(walkTo(game, at(112)))).toBe(-16);
    expect(riseOf(walkTo(game, at(160), { jumps: [at(116)] }))).toBe(16);
    expect(riseOf(walkTo(game, at(200)))).toBe(24);
    expect(riseOf(walkTo(game, at(260)))).toBe(16);
    expect(riseOf(hop(game, { from: at(272), to: at(350) }))).toBe(48);
    expect(riseOf(walkTo(game, at(520)))).toBe(24);
    expect(riseOf(walkTo(game, at(700)))).toBe(16);
  });

  it('runs along the fallen gopura in the Yard and drops off its end to the camp', () => {
    const { game, at } = routeGame('taProhm', 0);
    startAt(game, at(356), { onDeck: true });

    expect(riseOf(game.player)).toBe(66);
    expect(riseOf(hop(game, { to: at(390) }))).toBe(80);
    expect(riseOf(walkTo(game, at(460)))).toBe(80);
    expect(riseOf(walkTo(game, at(540)))).toBe(16);
  });

  it('walks on under the fallen gopura, with nothing over the road', () => {
    const { game, at } = routeGame('taProhm', 0);
    startAt(game, at(380));

    expect(riseOf(walkTo(game, at(480)))).toBe(16);
  });

  it('holds the Tunnels lesson shut until the block falls, then climbs it to the gallery', () => {
    const { game, at } = routeGame('taProhm', 1);
    startAt(game, at(150));
    walkTo(game, at(230), { jumps: [at(200)], limit: 40 });

    expect(game.player.x).toBeLessThan(at(224));

    step(game, 160);

    expect(game.fallingBlocks.find((block) => block.stays).state).toBe('landed');

    startAt(game, at(170));

    expect(riseOf(walkTo(game, at(250), { jumps: [at(178), at(204)] }))).toBe(64);
  });

  it('stops a jump under the squeeze ceiling and drops from the gallery into it', () => {
    const { game, at } = routeGame('taProhm', 1);
    startAt(game, at(530));

    expect(riseOf(walkTo(game, at(580)))).toBe(16);

    startAt(game, at(700));
    let highest = game.player.y;
    tap(game, 'jump');
    for (let i = 0; i < 40; i++) {
      step(game);
      highest = Math.min(highest, game.player.y);
    }

    expect(GROUND_Y - highest).toBeLessThan(16 + 40);
  });

  it('crosses the Gallery Roof: the root bridge, the steps to the tree, the stones, the trunk', () => {
    const { game, at } = routeGame('taProhm', 2);
    startAt(game, at(312));

    expect(riseOf(walkTo(game, at(630)))).toBe(48);
    expect(riseOf(walkTo(game, at(760), { jumps: [at(628), at(644), at(660)] }))).toBe(96);

    startAt(game, at(1230));

    expect(riseOf(hop(game, { from: at(1222), to: at(1294) }))).toBe(48);
    expect(riseOf(hop(game, { to: at(1350) }))).toBe(64);
    expect(riseOf(hop(game, { to: at(1420) }))).toBe(48);
    expect(riseOf(walkTo(game, at(1860)))).toBe(48);
  });

  it('runs over the gallery roof, then takes either way at its end: the hanging stones or down', () => {
    const over = routeGame('taProhm', 2);
    startAt(over.game, over.at(780));

    expect(riseOf(walkTo(over.game, over.at(990)))).toBe(96);
    expect(riseOf(hop(over.game, { from: over.at(996), to: over.at(1056) }))).toBe(112);
    expect(riseOf(hop(over.game, { to: over.at(1128) }))).toBe(120);
    expect(riseOf(hop(over.game, { to: over.at(1180) }))).toBe(48);

    const down = routeGame('taProhm', 2);
    startAt(down.game, down.at(960), { onDeck: true });

    expect(riseOf(walkTo(down.game, down.at(1036)))).toBe(48);
  });

  it('drops through the gallery roof into the gallery, and climbs out by the steps', () => {
    const { game, at } = routeGame('taProhm', 2);
    startAt(game, at(816), { onDeck: true });
    dropThrough(game, game.player);
    step(game, 40);

    expect(riseOf(game.player)).toBe(16);
    expect(riseOf(hop(game, { from: at(990), to: at(1040) }))).toBe(48);
  });

  it('comes down off the trunk into the Great Tree court in three hops, onto its lifted slab', () => {
    const { game, at } = routeGame('taProhm', 3);
    startAt(game, at(30));

    expect(riseOf(walkTo(game, at(120)))).toBe(0);
    expect(riseOf(walkTo(game, at(220)))).toBe(8);
    expect(riseOf(walkTo(game, at(330)))).toBe(16);
  });
});
