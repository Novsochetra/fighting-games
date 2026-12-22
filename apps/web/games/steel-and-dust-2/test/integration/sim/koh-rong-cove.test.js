import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../src/art/fx-colors.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { addDust } from '../../../src/sim/fx/particles.js';
import { raiseSpikes } from '../../../src/sim/hazards/spikes.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'kohRong');
const cove = mission.zones.at(-1);

function metTheBoss() {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);

  Object.assign(game.stage, { zoneIndex: mission.zones.length - 1, waveIndex: -1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.covers = [];

  game.camera.x = cove.left;
  stand(game, game.player, cove.at + 4);

  runTicks(game, 40);

  return game;
}

describe("the Anchor Chief's ship", () => {
  it('has him waiting on his deck, facing the stern, rather than walking in behind the heroes', () => {
    const game = metTheBoss();

    expect(game.boss?.kind).toBe('yutthka');
    expect(Math.abs(game.boss.x - (cove.left + 244))).toBeLessThan(24);
    expect(game.boss.facing).toBe(-1);
  });

  it('stands at the end of his deck, never walking on the spot, while the hero keeps to the stern castle', () => {
    const game = metTheBoss();
    game.player.invincible = 9999;

    let walkingOnTheSpot = 0;
    let nearest = Infinity;

    for (let tick = 0; tick < 600; tick++) {
      const was = game.boss.x;
      stand(game, game.player, cove.left + 40);
      runTicks(game, 1);

      walkingOnTheSpot += game.boss.state === 'walk' && game.boss.x === was ? 1 : 0;
      nearest = Math.min(nearest, game.boss.x);
    }

    const [deckEnd] = cove.bossBounds;
    expect(nearest).toBe(deckEnd);
    expect(walkingOnTheSpot).toBe(0);
  });

  it('lets two raiders out of the hatch and the cargo as he turns, once', () => {
    const game = metTheBoss();
    const raiders = () => game.fighters.filter((one) => one.side === 'enemy' && one !== game.boss);
    game.boss.hp = Math.floor(game.boss.maxHp * 0.4);
    game.player.invincible = 9999;

    runTicks(game, 2);

    expect(raiders()).toHaveLength(2);

    runTicks(game, 2);

    expect(raiders().length).toBeLessThanOrEqual(2);
  });

  it('throws up spray off the deck, not desert dust, and stomps up spouts of water', () => {
    const game = metTheBoss();
    game.particles = [];
    addDust(game, { x: cove.left + 150, y: 168, count: 2 });

    game.projectiles = [];
    raiseSpikes(game, game.boss, { count: 2, gap: 20, every: 4, bothWays: false });

    expect(game.particles.every((dust) => dust.color === FX_COLORS.seaSpray)).toBe(true);
    expect(game.projectiles.every((spike) => spike.style === 'sea')).toBe(true);
  });

  it('is on his deck the moment the lamp lift sets the heroes down', () => {
    const game = createTestGame();
    selectMission(game, mission.index);
    startPlay(game);

    const hill = mission.zones.at(-2);
    Object.assign(game.stage, {
      zoneIndex: mission.zones.length - 2,
      waveIndex: 3,
      spawnQueue: [],
    });
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
    game.covers = [];

    openExit(game, hill);
    game.camera.x = hill.exit.fromCameraX;
    stand(game, game.player, hill.exit.x + hill.exit.width / 2);

    runTicks(game, hill.exit.brace + hill.exit.ride - 20);

    // he already stands there as the ride's last frames show the deck
    expect(game.fighters.some((fighter) => fighter.kind === 'yutthka')).toBe(true);

    runTicks(game, 21);

    expect(game.stage.zoneIndex).toBe(mission.zones.length - 1);

    runTicks(game, 3);

    expect(game.boss?.kind).toBe('yutthka');
    expect(Math.abs(game.boss.x - (cove.left + 244))).toBeLessThan(24);
  });

  it('keeps him on his main deck, never on the quay before the door', () => {
    const game = metTheBoss();
    game.boss.x = cove.left + 360;

    runTicks(game, 1);

    expect(game.boss.x).toBeLessThanOrEqual(cove.left + 296);
  });
});
