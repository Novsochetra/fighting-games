import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FIGHT_TRAILS } from '../../../src/data/fight-trails/index.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { dash, startMove } from '../../../src/sim/fighters/actions.js';
import { moveTrailOf } from '../../../src/sim/fighters/move-trail.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { snapshotGame } from '../../support/snapshot.js';
import { createPlayingGame, press, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const { angkor: TRAIL } = FIGHT_TRAILS;
const everyMove = Object.keys(heroMoves('angkor', 'sword'));
const shadowed = everyMove.filter((id) => TRAIL.moves[id].shadows);

function stand({ airborne = false } = {}) {
  const game = createPlayingGame({ settings: { hero: 'angkor' } });
  runTicks(game, 30);
  const { player } = game;
  player.x += 120;
  player.facing = 1;
  if (airborne) {
    Object.assign(player, { airborne: true, state: 'air', y: player.y - 90, vy: 0 });
  }

  return game;
}

function addRaider(game) {
  const { player } = game;
  spawnEnemy(game, 'grunt', player.facing);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: player.x + player.facing * 20, hp: 500 });
  raider.y = player.y;
  raider.ai.cooldown = 999;
}

function shadowsOver(game, ticks) {
  const seen = new Set();
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    game.player.afterimages.forEach((image) => seen.add(image));
  }

  return [...seen];
}

const isAerial = (id) => id.startsWith('A');

describe('the pale gold the Angkor Warrior leaves', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
    FIGHT_TRAILS.angkor = TRAIL;
  });

  it.each(shadowed)('is his own shape, clear of any arc, as he rushes in %s', (id) => {
    const game = stand({ airborne: isAerial(id) });
    startMove(game, game.player, id);
    const { shadowFrame } = moveTrailOf(TRAIL, game.player.move);
    const shadows = shadowsOver(game, 70);
    expect(shadows.length).toBeGreaterThan(0);
    shadows.forEach((image) => expect(image).toMatchObject({ statue: true, sprite: shadowFrame }));
    runTicks(game, 40);
    expect(game.player.afterimages).toEqual([]);
  });

  it('follows him as he dashes', () => {
    const game = stand();
    dash(game, game.player, 1);
    expect(shadowsOver(game, 17).length).toBeGreaterThan(1);
  });

  // one more came out at his feet when the last stab was done
  it('throws needles off his blade for each stab of Hundred Needles, ringed ones last', () => {
    const game = stand();
    startMove(game, game.player, 'S3');
    const { turns } = moveTrailOf(TRAIL, game.player.move).sweep;
    const seen = new Set();
    for (let i = 0; i < 80; i++) {
      runTicks(game, 1);
      game.player.sweeps.forEach((sweep) => seen.add(sweep));
    }

    const thrown = [...seen];
    expect(thrown).toHaveLength(6);
    expect(thrown.map(({ sprite }) => sprite)).toEqual([
      ...Array(5).fill('angkorNeedles'),
      'angkorLance',
    ]);
    expect(thrown.map(({ at }) => at.up)).toEqual(turns.map(({ up }) => up));
  });

  // the recorded fights hold only if a trail is drawn and nothing more. He runs on after it, as the
  // dust of his strides is timed by when his animation started and draws from Math.random
  it.each([...everyMove, 'dash'])('changes nothing in the fight: %s', (id) => {
    const fight = () => {
      Math.random = seededRandom(31);
      const game = stand({ airborne: isAerial(id) });
      addRaider(game);
      const start = id === 'dash' ? dash : startMove;
      start(game, game.player, id === 'dash' ? 1 : id);
      press(game, 'right');
      const seen = [];
      for (let i = 0; i < 160; i++) {
        runTicks(game, 1);
        seen.push(snapshotGame(game));
      }

      return seen;
    };
    const withTrail = fight();
    delete FIGHT_TRAILS.angkor;
    expect(fight()).toEqual(withTrail);
  });
});
