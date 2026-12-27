import { afterEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const NORMAL = 1;

// the ticks the outer wall's last men come at, by kind, while the hero stands and waits
function lastMen(difficulty) {
  Math.random = seededRandom(7);
  const { game, zone } = openZone(zoneOf('wall'));
  // those at their posts since the start are long beaten
  tick(game);
  game.fighters = [game.player];
  const wave = zone.waves.at(-1);
  const x = wave.at + 20;
  game.settings.difficulty = difficulty;
  game.stage.waveIndex = zone.waves.length - 2;
  game.camera.x = x - VIEW_WIDTH / 2;
  game.arena = { left: zone.left, right: zone.right };
  Object.assign(game.player, { x, y: floorBelow(game.terrain, x, 0), entering: false });
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));

  const came = [];
  const known = new Set([game.player]);
  for (let i = 0; i < 700; i++) {
    game.player.hp = game.player.maxHp;
    tick(game);
    for (const man of game.fighters.filter((one) => !known.has(one))) {
      known.add(man);
      came.push([man.kind, i]);
    }
  }

  return came;
}

describe('the last men over the outer wall', () => {
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('come one by one, the slow one first, so he is there with the rest', () => {
    const came = lastMen(NORMAL);
    const waits = came.slice(1).map(([, at], i) => at - came[i][1]);

    expect(came.map(([kind]) => kind)).toEqual(['shield', 'hauler', 'knife', 'runner']);
    expect(waits).toEqual([100, 100, 100]);
  });

  it('are one fewer on Easy', () => {
    expect(lastMen(0).map(([kind]) => kind)).toEqual(['shield', 'hauler', 'knife']);
  });
});
