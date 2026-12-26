import { describe, expect, it } from 'vitest';
import { SHADOW_CREW } from '../../../src/data/ultimates/shadow-crew.js';
import { isPitchDark } from '../../../src/render/fighters/world-dims.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { LAND_AT, WAVE_AT } from '../../../src/sim/ultimates/crew-timing.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const BLACK_ON_LANDING = SHADOW_CREW.blackTicks + WAVE_AT - LAND_AT;

function lastRaiderStanding() {
  const game = createPlayingGame({ settings: { hero: 'breakspin' } });
  runTicks(game, 30);
  spawnEnemy(game, 'grunt', 1);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: game.player.x + 60, hp: 400, maxHp: 400 });
  game.stage.spawnQueue = [];
  game.ultMeter = 100;

  return { game, raider };
}

function watchUltimate(game, { raider, fallsAt }) {
  tap(game, 'ult');

  // slow motion skips ticks, so the tap may not have loosed it yet
  while (game.player.state !== 'ult') {
    runTicks(game, 1);
  }

  const ticks = [];
  while (game.player.state === 'ult') {
    raider.hp = game.player.stateTime < fallsAt - 1 ? raider.maxHp : 1;
    const isLit = game.summons.some(({ sprite }) => sprite === 'breakspinBeams');
    const { ultFreeze, slowMotion } = game;
    ticks.push({ isBlack: isPitchDark(game), isIntro: ultFreeze > 0, isLit, slowMotion });
    runTicks(game, 1);
  }

  return ticks;
}

// Bug: the screen stayed black for over a second when the last raider or the boss fell to the blow
// that lands in the black, as slow motion ran it at a third of the speed; and on its last tick the
// beams of light had gone out, so the black was empty
describe("the black of Break Spin's ultimate", () => {
  it('is over as fast when his landing fells the last raider, and never without its light', () => {
    const { game, raider } = lastRaiderStanding();
    const ticks = watchUltimate(game, { raider, fallsAt: LAND_AT });
    const black = ticks.filter(({ isBlack, isIntro }) => isBlack && !isIntro);

    expect(raider.state).toBe('ko');
    expect(black).toHaveLength(BLACK_ON_LANDING);
    expect(black.every(({ isLit }) => isLit)).toBe(true);
  });

  it('gives the slow motion of the last raider down to the wave after it', () => {
    const { game, raider } = lastRaiderStanding();
    const ticks = watchUltimate(game, { raider, fallsAt: LAND_AT });
    const afterBlack = ticks.slice(ticks.findLastIndex(({ isBlack }) => isBlack) + 1);

    expect(afterBlack[0].slowMotion).toBeGreaterThan(30);
  });

  it('is as short at the start when he looses it in slow motion', () => {
    const { game, raider } = lastRaiderStanding();
    game.slowMotion = 42;
    const ticks = watchUltimate(game, { raider, fallsAt: Infinity });
    const intro = ticks.filter(({ isIntro }) => isIntro);

    expect(intro).toHaveLength(SHADOW_CREW.intro);
  });
});
