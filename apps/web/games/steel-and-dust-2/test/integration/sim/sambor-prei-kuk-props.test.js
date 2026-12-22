import { describe, expect, it } from 'vitest';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stand } from '../../support/ride-game.js';
import { SAMBOR, zoneOf } from '../../support/sambor-route.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const DIG = zoneOf('dig');
const BLOWS = [0, 9, 18, 27];
// how long after the prop starts to give a player thinks of leaving
const SEEN = 16;

// the hero before the Dig's first prop, no raider about, `from` it (left of it below 0) and facing it
function beforeProp(from) {
  const game = createTestGame({ settings: { hero: 'moss' } });
  selectMission(game, SAMBOR.index);
  startPlay(game);
  game.gateRun = null;
  game.fighters = [game.player];

  const [prop] = game.timberProps;
  Object.assign(game.stage, { zoneIndex: DIG, waveIndex: -1 });
  stand(game, game.player, prop.x + from);
  game.player.facing = -Math.sign(from);
  game.camera.x = SAMBOR.zones[DIG].left;

  return { game, prop };
}

// four blows on end, and then out by the way he came
function strikeAndLeave(game, prop, away) {
  let since = 0;
  for (let time = 0; time < 140; time++) {
    game.input.pressed.light = BLOWS.includes(time);
    since += prop.state === 'standing' ? 0 : 1;
    game.input.held[away] = since > SEEN && game.player.state !== 'attack';
    runTicks(game, 1);
  }
}

describe("the Dig's props, for a hero who ends his combo on one", () => {
  it.each([
    ['left', -42],
    ['right', 42],
  ])('give him the time to walk back out to the %s', (away, from) => {
    const { game, prop } = beforeProp(from);
    strikeAndLeave(game, prop, away);

    expect(prop.state).toBe('fallen');
    expect(game.player.hp).toBe(game.player.maxHp);
  });
});
