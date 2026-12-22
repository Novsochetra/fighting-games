import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { isConvoy } from '../../../src/sim/hazards/boat-motion.js';
import { seededRandom } from '../../support/seeded-random.js';
import { hop, routeGame, startAt, step } from '../../support/route-walker.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const PHNOM_DA = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const CANAL = PHNOM_DA.zones.findIndex((zone) => zone.scene === 'canal');
const LAKE = PHNOM_DA.terrain.water.find((span) => span.lake);
const [JETTY, KERB, HEAD, BOARDS, TRUNK] = PHNOM_DA.terrain.platforms.filter(
  ({ x, width, bare }) => bare && x > LAKE.from && x + width < LAKE.to,
);

const ferryOf = (game) => game.boats.find((boat) => isConvoy(boat));

// the hero on the ferry's canopy until its middle is that far along
function onTheCanopyTo(x) {
  const { game } = routeGame('phnomDa', CANAL);
  startAt(game, LAKE.from + 50, { onDeck: true });
  const ferry = ferryOf(game);
  const [canopy] = ferry.roofs;
  const ride = () => {
    Object.assign(game.player, { x: canopy.x + canopy.width / 2, y: canopy.y });
    step(game);
  };
  while (canopy.x + canopy.width / 2 < x) {
    ride();
  }

  return { game, ferry };
}

const underTheGate = () => onTheCanopyTo(KERB.x + 10);
// she sails on while he gets ready, and a jump off her carries him the further for it
const byTheJetty = () => onTheCanopyTo(JETTY.x - 76);

describe('the old jetty', () => {
  it('takes him from the canopy up onto its boards as she goes by, and on to the gate by a leap', () => {
    const { game } = byTheJetty();
    const { hp } = game.player;
    hop(game, { to: JETTY.x + 34, settle: 0 });
    expect(game.player.y).toBe(JETTY.y);

    hop(game, { to: JETTY.x + 58 });
    expect(game.player.hp).toBe(hp);
    expect(game.player.y).toBe(KERB.y);
  });

  it('never keeps him: once she has gone on he comes back to her by the water', () => {
    const { game, ferry } = byTheJetty();
    hop(game, { to: JETTY.x + 34, settle: 0 });
    step(game, 420);
    expect(game.player.y).toBe(JETTY.y);

    hop(game, { to: JETTY.x - 40, settle: 0 });
    step(game, 120);
    expect(game.player.y).toBeLessThanOrEqual(ferry.y);
    expect(game.player.x).toBeGreaterThan(ferry.x);
  });
});

describe('the old water gate in mid-canal', () => {
  it('takes him from the canopy up onto its kerb and its tall pier, and lets him down on the ferry', () => {
    const { game, ferry } = underTheGate();
    const { hp } = game.player;
    hop(game, { to: KERB.x + 40, settle: 0 });
    expect(game.player.y).toBe(KERB.y);

    hop(game, { from: KERB.x + KERB.width - 34, to: HEAD.x + 18 });
    expect(game.player.y).toBe(HEAD.y);

    const onward = Math.max(HEAD.x + 60, ferry.x + 60);
    hop(game, { to: onward, settle: 0 });
    expect(game.player.hp).toBe(hp);
    expect([ferry.y, ...ferry.roofs.map(({ y }) => y)]).toContain(game.player.y);
  });

  it('never keeps him: once the ferry has gone on he comes back to it by the water', () => {
    const { game, ferry } = underTheGate();
    hop(game, { to: KERB.x + 40, settle: 0 });
    step(game, 500);
    expect(game.player.y).toBe(KERB.y);

    hop(game, { to: KERB.x - 40, settle: 0 });
    step(game, 120);
    expect(game.player.y).toBeLessThanOrEqual(ferry.y);
    expect(game.player.x).toBeGreaterThan(ferry.x);
  });
});

describe.each([
  ['the last boards past the gate', BOARDS, 32],
  ['the trunk of the drowned tree', TRUNK, 48],
])('%s', (name, perch, rise) => {
  const bySide = () => onTheCanopyTo(perch.x - 76);

  it('takes him from the canopy as she goes by it, and lets him down on her again', () => {
    const { game, ferry } = bySide();
    const { hp } = game.player;
    hop(game, { to: perch.x + 24, settle: 0 });
    expect(game.player.y).toBe(184 - rise);
    expect(game.player.y).toBe(perch.y);

    const off = perch.x + perch.width + 30;
    while (ferry.x + ferry.width < off + 30) {
      step(game);
    }

    hop(game, { to: off, settle: 0 });
    expect(game.player.hp).toBe(hp);
    expect([ferry.y, ...ferry.roofs.map(({ y }) => y)]).toContain(game.player.y);
  });

  it('never keeps him: once she has gone on he comes back to her by the water', () => {
    const { game, ferry } = bySide();
    hop(game, { to: perch.x + 24, settle: 0 });
    step(game, 500);
    expect(game.player.y).toBe(perch.y);

    hop(game, { to: perch.x - 40, settle: 0 });
    step(game, 120);
    expect(game.player.y).toBeLessThanOrEqual(ferry.y);
    expect(game.player.x).toBeGreaterThan(ferry.x);
  });
});

describe('the raid with the hero up on the gate', () => {
  beforeEach(() => {
    Math.random = seededRandom(77);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('leaves no raider behind on it once the ferry has sailed on', { timeout: 30000 }, () => {
    const { game, ferry } = underTheGate();
    const hold = (ticks) => {
      for (let tick = 0; tick < ticks; tick++) {
        Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
        runTicks(game, 1);
      }
    };

    Object.assign(game.player, { x: KERB.x + 50, y: KERB.y });
    hold(140);
    Object.assign(game.player, { x: ferry.x + 60, y: ferry.y });
    hold(400);

    const onTheGate = ({ side, x, y }) =>
      side === 'enemy' && y <= KERB.y && x > KERB.x - 10 && x < HEAD.x + HEAD.width + 10;

    expect(ferry.x).toBeGreaterThan(HEAD.x);
    expect(game.fighters.filter(onTheGate)).toEqual([]);
  });
});
