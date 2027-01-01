import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { surfaceAt } from '../../../../src/data/missions/floods.js';
import { planClimb } from '../../../../src/sim/brains/enemy/climb.js';
import { planLeap } from '../../../../src/sim/brains/enemy/leap.js';
import { placeOnGround } from '../../../../src/sim/fighters/terrain-motion.js';
import { stopStruckSwimmer } from '../../../../src/sim/hazards/swim-in.js';
import { selectMission, startPlay } from '../../../../src/sim/stage/flow.js';
import { missionOf } from '../../../../src/sim/stage/mission.js';
import { spawnEnemy } from '../../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../../src/sim/stage/terrain.js';
import { createTestGame } from '../../../support/test-game.js';

const DAWN = MISSIONS.findIndex(({ theme }) => theme === 'banteaySreiDawn');
const MOAT = MISSIONS[DAWN].zones[2].left;
const VIEW = 384;
const BRIDGE = 184 - 56;
const JETTY = 184 - 26;
const RAFT = 184 + 2;

function atTheMoat(heroAt = 480) {
  const game = createTestGame();
  selectMission(game, DAWN);
  startPlay(game);
  game.player.x = MOAT + heroAt;
  game.camera.x = game.player.x - VIEW / 2;

  return game;
}

const walker = (offset, y, facing) => ({
  x: MOAT + offset,
  y,
  facing,
  state: 'walk',
  walkDirection: 1,
  def: {},
  ai: {},
});

describe('a raider of a road that keeps them dry', () => {
  it('walks in on the deck that lies over the deep water', () => {
    const game = atTheMoat();
    const raider = spawnEnemy(game, 'knife', 1);

    expect(groundAt(game.terrain, raider.x)).toBeGreaterThan(surfaceAt(game.terrain, raider.x));
    expect(raider).toMatchObject({ y: JETTY, facing: -1, byDeck: true });
  });

  it('comes in from the other side where the water has no deck', () => {
    const game = atTheMoat(196);
    const raider = spawnEnemy(game, 'knife', 1);

    expect(raider.facing).toBe(1);
  });

  it('leaps from one half of the broken bridge to the other', () => {
    const { terrain } = atTheMoat();
    const landing = planLeap(terrain, walker(204, BRIDGE, 1), MOAT + 340);

    expect(landing - MOAT).toBeGreaterThanOrEqual(270);
    expect(landing - MOAT).toBeLessThan(300);
  });

  it('lets himself down to a hero on the raft, but never into the water beside it', () => {
    const game = atTheMoat();
    const hero = { x: MOAT + 284, y: RAFT };
    const planFrom = (offset) =>
      planClimb(game.terrain, walker(offset, BRIDGE, -1), hero, missionOf(game));

    expect(planFrom(280)).toEqual({ action: 'drop' });
    expect(planFrom(330)).toBeNull();
  });

  it('goes under when he is struck on his way in, and hangs over no water for ever', () => {
    const game = atTheMoat();
    const raider = { ...walker(-40, 212, 1), entering: true, swims: true, state: 'juggle' };
    stopStruckSwimmer(game, raider);

    expect(raider).toMatchObject({ entering: false, swims: false });
  });
});

it('one who blinks over deep water comes out on the deck there', () => {
  const { terrain } = atTheMoat();
  const raider = walker(330, RAFT, 1);
  placeOnGround(terrain, raider);

  expect(raider.y).toBe(BRIDGE);
});
