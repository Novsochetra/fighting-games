import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { drawChainHook } from '../../../src/render/fx/warden-hazards.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { bodyPoint } from '../../../src/sim/fighters/body-point.js';
import { fistAt } from '../../../src/sim/hazards/chain-fist.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { recordingPainter } from '../render/fx/fx-recorder.js';
import { createTerrainGame } from '../../support/terrain-game.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const GOAD = {
  fist: { 3: { ahead: 21, up: 19 } },
  bite: 9,
  line: 'bones',
  end: 'glint',
  size: 1,
  sound: 'swingSpear',
};
const SHEETS = {
  images: Object.fromEntries(
    Object.keys(FX_SPRITES).map((name) => [name, { recordingId: () => name }]),
  ),
  ready: Object.fromEntries(Object.keys(FX_SPRITES).map((name) => [name, true])),
  tints: new Map(),
};

// a thrower at x 270 with a hook of his own, or the Warden Ox's
function throwing(hook) {
  const heard = [];
  const game = createTerrainGame({ length: 1200 }, { io: { sfx: (key) => heard.push(key) } });
  Object.assign(game, { arena: { left: 0, right: 384 }, crates: [] });
  Object.assign(game.stage, { spawnQueue: [], waveIndex: 0, waveDelay: -99999 });
  Object.assign(game.player, { x: 150, y: GROUND_Y });
  const thrower = spawnRaiderAt(game, 'brute', { x: 270, y: GROUND_Y });
  thrower.def = { ...thrower.def, hook };
  thrower.facing = -1;
  startMove(game, thrower, 'chainHook');
  runTicks(game, thrower.move.startup + 2);

  return { game, thrower, heard, hook: game.projectiles.find(({ kind }) => kind === 'chainHook') };
}

const spritesOf = (hook) => {
  const { painter, log } = recordingPainter();
  drawChainHook(painter, hook, SHEETS);

  return new Set(log.join('\n').match(/bones|glint|chain|hook/g));
};

describe('a hook of the thrower’s own', () => {
  beforeEach(() => {
    Math.random = () => 0.5;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('leaves his hands where his own frames hold it, with its own sound', () => {
    const { thrower, heard } = throwing(GOAD);

    expect(fistAt(thrower, 3)).toEqual(bodyPoint(thrower, GOAD.fist[3]));
    expect(fistAt(thrower, 8)).toEqual(fistAt(thrower, 3));
    expect(heard).toContain('swingSpear');
    expect(heard).not.toContain('chainHook');
  });

  it('stops as far short of the hero as it is told', () => {
    const { game, thrower, hook } = throwing(GOAD);
    for (let i = 0; i < 80 && hook.state !== 'pull'; i++) {
      runTicks(game, 1);
    }

    runTicks(game, 1);
    expect(hook.x - game.player.x).toBeCloseTo(GOAD.bite * thrower.scale);
  });

  it('is drawn from its own strips, and the Warden Ox’s from his', () => {
    expect(spritesOf(throwing(GOAD).hook)).toEqual(new Set(['bones', 'glint']));
    expect(spritesOf(throwing(undefined).hook)).toEqual(new Set(['chain', 'hook']));
  });
});
