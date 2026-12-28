import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { MOAT } from '../../../src/data/moat.js';
import { startCoop } from '../../../src/sim/coop/partner.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { updateMoat } from '../../../src/sim/hazards/moat.js';
import { startPlay, selectMission } from '../../../src/sim/stage/flow.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, press, release, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'banteayChhmar');
const moat = mission.zones.findIndex((zone) => zone.scene === 'moat');
const lake = mission.terrain.water.find((span) => span.lake);
// a raider is left this long to come at them before he is beaten
const FIGHT = 300;

function atTheQuay() {
  const game = createTestGame();
  startCoop(game, 'ember');
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;
  Object.assign(game.stage, { zoneIndex: moat, waveIndex: -1, roadFrom: lake.from - 400 });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.arena = null;
  heroesOf(game).forEach((hero, i) => stand(game, hero, lake.from - 40 - i * 14));
  game.camera.x = game.player.x - 160;

  return game;
}

const warBoat = (game) => game.boats.find((boat) => boat.stage);
const foes = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

function fight(game, seen) {
  for (const foe of foes(game)) {
    seen.set(foe, (seen.get(foe) ?? 0) + 1);
    if (seen.get(foe) === FIGHT && foe.state !== 'ko') {
      knockOut(game, foe, 1);
    }
  }
}

// both walk to `to` and stay, unhurt, while the game runs until `done`
function play(game, { to, done, seen = new Map(), limit = 3600 }) {
  let ticks = 0;
  for (; ticks < limit && !done(); ticks++) {
    for (const hero of heroesOf(game)) {
      hero.hp = hero.maxHp;
      (hero.input ?? game.input).held.right = hero.x < to();
    }

    fight(game, seen);
    runTicks(game, 1);
  }

  release(game, 'right');

  return ticks;
}

describe('the moat before the war boat has come', () => {
  it('gives a hero who falls in back to the quay, not to a deck nobody sees', () => {
    const game = atTheQuay();
    const { player } = game;
    Object.assign(player, { x: lake.from + 60, y: lake.level + 4, airborne: true, state: 'air' });
    updateMoat(game);

    expect(warBoat(game).absent).toBe(true);
    expect(player).toMatchObject({ x: lake.from - MOAT.bankIn, airborne: false });
  });
});

describe('two heroes over the moat of Banteay Chhmar', () => {
  it('are fetched, carried through both fights and set down as the boat goes back into the wall', () => {
    const game = atTheQuay();
    const boat = warBoat(game);
    const seen = new Map();
    const stages = new Set();
    const kinds = new Set();
    const watch = (done) => () => {
      stages.add(boat.stage);
      foes(game).forEach((foe) => kinds.add(foe.kind));

      return done();
    };

    play(game, { to: () => lake.from - 8, done: watch(() => boat.stage === 'moored'), seen });
    expect(boat.x).toBe(lake.from);

    const sailed = play(game, {
      to: () => boat.x + 90,
      done: watch(() => boat.stage === 'arrived'),
      seen,
      limit: 4800,
    });
    expect(sailed / 60).toBeGreaterThan(35);
    expect(sailed / 60).toBeLessThan(60);
    expect(boat.x + boat.width).toBe(lake.to);
    expect([...kinds].sort()).toEqual(['grunt', 'knife', 'sling', 'stoneshield', 'stonespear']);
    expect(game.stage.zoneIndex).toBe(moat);

    play(game, {
      to: () => lake.to + 50,
      done: watch(() => game.stage.zoneIndex > moat),
      seen,
    });
    expect([...stages]).toEqual(
      expect.arrayContaining(['coming', 'moored', 'crossing', 'arrived', 'backing', 'turning']),
    );
    expect(boat.stage).toBe('carved');
    expect(game.terrain.platforms).not.toContain(boat);
    heroesOf(game).forEach((hero) => expect(hero.x).toBeGreaterThan(lake.to - 8));
  });

  it('can jump from the deck up onto the carved canopy, and ride on it', () => {
    const game = atTheQuay();
    const boat = warBoat(game);
    play(game, { to: () => lake.from - 8, done: () => boat.stage === 'moored' });
    const [roof] = boat.roofs;
    Object.assign(game.player, { x: roof.x + roof.width / 2, y: boat.y, airborne: false });

    press(game, 'jump');
    runTicks(game, 1);
    release(game, 'jump');
    runTicks(game, 400);

    expect(boat.stage).toBe('crossing');
    expect(game.player.y).toBe(boat.y - 48);
    expect(game.player.x).toBeGreaterThan(roof.x);
    expect(game.player.x).toBeLessThan(roof.x + roof.width);
  });

  it('wait for the second hero a while, then cast off with one', () => {
    const game = atTheQuay();
    const boat = warBoat(game);
    play(game, { to: () => lake.from - 8, done: () => boat.stage === 'moored' });
    Object.assign(game.player, { x: boat.x + 90, y: boat.y, airborne: false });

    runTicks(game, 60);
    expect(boat.stage).toBe('moored');

    runTicks(game, 240);
    expect(boat.stage).toBe('crossing');
  });
});
