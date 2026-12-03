import { describe, expect, it } from 'vitest';
import { MOAT } from '../../../src/data/moat.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

// Bug: once the rope bridge over the Kulen Trail's gully gave way, the hero could not walk on: his
// feet stopped at the gully's edge as at a moat's, and only a jump took him over. He now walks off
// the edge, falls in and climbs out on the far side, a little hurt
const PHNOM_KULEN = 13;
const LIMIT = 400;

function trailGully() {
  const game = createTestGame();
  selectMission(game, PHNOM_KULEN);
  startPlay(game);
  runTicks(game, 2);

  const [gully] = game.terrain.water;
  const { player } = game;
  Object.assign(player, { x: gully.from - 30, facing: 1 });
  game.camera.x = gully.from - 192;

  return { game, gully, player };
}

function bridgeGone(game) {
  const { terrain } = game;
  terrain.platforms = terrain.platforms.filter((platform) => platform.kind !== 'fallingPlanks');
  game.fallingPlanks = [];
}

function walkOn(game, gully, { jump = false } = {}) {
  const { input, player } = game;
  input.held.right = true;
  let jumpLeft = jump;

  for (let tick = 0; tick < LIMIT && player.x < gully.to + MOAT.bankIn + 8; tick++) {
    if (jumpLeft && !player.airborne && player.x >= gully.from - 8) {
      input.pressed.jump = true;
      jumpLeft = false;
    }

    // a raider's hit would spoil the health the test counts
    game.fighters = [player];
    runTicks(game, 1);
  }
}

describe('the gully on the Kulen Trail with its bridge gone', () => {
  it('lets the hero walk off its edge, fall in and climb out on the far side, a little hurt', () => {
    const { game, gully, player } = trailGully();
    const health = player.hp;
    bridgeGone(game);

    walkOn(game, gully);

    expect(player.x).toBeGreaterThan(gully.to);
    expect(player.airborne).toBe(false);
    expect(player.hp).toBe(health - MOAT.heroDamage);
  });

  it('still lets him jump it and keep all his health', () => {
    const { game, gully, player } = trailGully();
    const health = player.hp;
    bridgeGone(game);

    walkOn(game, gully, { jump: true });

    expect(player.x).toBeGreaterThan(gully.to);
    expect(player.hp).toBe(health);
  });
});
