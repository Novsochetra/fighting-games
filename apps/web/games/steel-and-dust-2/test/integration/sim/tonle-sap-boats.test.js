import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { LAKE } from '../../../src/data/boats.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { MOAT } from '../../../src/data/moat.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, press, runTicks } from '../../support/test-game.js';

const TONLE_SAP = MISSIONS.findIndex((mission) => mission.theme === 'tonleSap');
const CHASE = MISSIONS[TONLE_SAP].zones.findIndex((zone) => zone.lake);
const originalRandom = Math.random;

const convoyOf = (game) => game.boats.filter((boat) => !boat.raiders);
const raiderBoatsOf = (game) => game.boats.filter((boat) => boat.raiders);

// the hero on the near bank, the Stilt Village behind them, at the first boat's stern
function chaseGame() {
  const game = createTestGame();
  selectMission(game, TONLE_SAP);
  startPlay(game);
  game.stage.zoneIndex = CHASE;
  const [first] = convoyOf(game);
  Object.assign(game.player, { x: first.x - 20, y: first.y, facing: 1 });
  game.camera.x = first.x - 120;

  return { game, first };
}

function holdHealth(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
  }
}

describe('the boat chase across the Tonle Sap', () => {
  beforeEach(() => {
    Math.random = seededRandom(13);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('waits at the bank until the hero walks aboard, then carries them across', () => {
    const { game, first } = chaseGame();
    const moored = first.x;

    holdHealth(game, 30);
    expect(first.x).toBe(moored);

    press(game, 'right');
    holdHealth(game, 120);
    expect(convoyOf(game).every((boat) => boat.sailing)).toBe(true);
    expect(first.x).toBeGreaterThan(moored + 40);
    expect(game.player.y).toBe(first.y);
    expect(game.player.x).toBeGreaterThan(first.x);
  });

  it('brings every raider in on an engine boat that comes alongside', () => {
    const { game } = chaseGame();

    press(game, 'right');
    holdHealth(game, 90);
    const raiders = game.fighters.filter((fighter) => fighter.side === 'enemy');
    expect(raiders.length).toBeGreaterThan(0);
    expect(raiderBoatsOf(game).length).toBe(raiders.length);
    expect(raiders.every((raider) => raider.y < LAKE.level)).toBe(true);

    holdHealth(game, 200);
    expect(raiderBoatsOf(game).every((boat) => boat.state !== 'racing')).toBe(true);
    expect(game.fighters.filter((fighter) => fighter.aboard)).toEqual([]);
  });

  it('hauls the hero out of the lake onto a deck, a little worse for the fall', () => {
    const { game } = chaseGame();
    game.fighters = [game.player];
    const lead = convoyOf(game).at(-1);
    const ahead = lead.x + lead.width + 60;
    Object.assign(game.player, { x: ahead, y: lead.y - 30, airborne: true, state: 'air', vx: 0 });
    game.camera.x = ahead - 190;
    const hp = game.player.hp;

    runTicks(game, 60);
    expect(game.player.hp).toBe(hp - MOAT.heroDamage);
    expect(game.player.airborne).toBe(false);
    expect(convoyOf(game).some((boat) => boat.y === game.player.y)).toBe(true);
  });

  it('moors the lead boat against the far bank and stops the whole convoy there', () => {
    const { game } = chaseGame();
    const lake = game.terrain.water.find((span) => span.lake);
    press(game, 'right');
    game.fighters = [game.player];
    game.stage.spawnQueue = [];

    for (let i = 0; i < 3000; i++) {
      game.fighters = game.fighters.filter((fighter) => fighter === game.player);
      game.player.hp = game.player.maxHp;
      runTicks(game, 1);
    }

    const convoy = convoyOf(game);
    const lead = convoy.at(-1);
    expect(lead.x + lead.width).toBeCloseTo(lake.to, 5);
    expect(convoy.every((boat) => boat.x === boat.mooring)).toBe(true);
  });
});
