import { describe, expect, it, vi } from 'vitest';
import { HERO_THEMES } from '../../../src/art/hero-themes.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { createView } from '../../../src/render/create-view.js';
import { drawFighters } from '../../../src/render/draw-fighters.js';
import { drawWorld } from '../../../src/render/draw-world.js';
import { drawWaterBefore } from '../../../src/render/draw-waters.js';
import { keepMissionEnemies } from '../../../src/render/fighters/enemy-sheets.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { LAND_AT, WAVE_AT } from '../../../src/sim/ultimates/crew-timing.js';
import { CUT_AT, KNEEL_AT } from '../../../src/sim/ultimates/storm-timing.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

vi.mock('../../../src/render/draw-waters.js', async (importOriginal) => ({
  ...(await importOriginal()),
  drawWaterBefore: vi.fn(),
}));

function recordedView() {
  const createCanvas = (width, height) => Object.assign(new RecordingCanvas(), { width, height });
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),
    createCanvas,
    createImage: () => new FakeImage(),
    baseUrl: '',
  });

  return { view, log: screen.recording.log };
}

function roadWithRaidersAndCoin(hero, stateTime) {
  const game = createPlayingGame({ settings: { hero } });
  runTicks(game, 30);
  const { player, camera } = game;
  const x = camera.x + 200;
  for (const [kind, state] of [
    ['grunt', 'ko'],
    ['scrapper', 'idle'],
  ]) {
    spawnEnemy(game, kind, 1);
    runTicks(game, 1);
    Object.assign(game.fighters.at(-1), { entering: false, x, y: player.y, state });
  }

  Object.assign(player, { x, state: 'ult', stateTime, ultFrame: ['win', 0] });
  game.loot = [{ kind: 'coin', x, y: player.y, time: 0, phase: 0, landed: true }];

  return game;
}

function drawnOrder(hero, stateTime) {
  const { view, log } = recordedView();
  const game = roadWithRaidersAndCoin(hero, stateTime);
  keepMissionEnemies(view.enemySheets, game.missionIndex);
  log.length = 0;
  drawFighters(view.painter, { game, view, cameraX: game.camera.x });

  const at = (part) => log.findIndex((call) => call.includes(part));
  const sheetOf = (state) => {
    const { def } = game.fighters.find((fighter) => fighter.state === state);

    return `img(${ENEMY_SPRITES[def.sprite].file}`;
  };

  return {
    night: at(`fillStyle=${HERO_THEMES[hero].ult.dim}`),
    coin: at('img(coin'),
    fallen: at(sheetOf('ko')),
    standing: at(sheetOf('idle')),
  };
}

describe("the night of Break Spin's ultimate", () => {
  // Bug: with a fallen raider on the road the loot was drawn over the black, and shone on in it
  it('lies over the loot and under every fighter, the fallen too', () => {
    const { night, coin, fallen, standing } = drawnOrder('breakspin', LAND_AT);
    expect(coin).toBeGreaterThan(-1);
    expect(night).toBeGreaterThan(coin);
    expect(fallen).toBeGreaterThan(night);
    expect(standing).toBeGreaterThan(night);
  });

  it('is not laid for another hero, whose ultimate dims the raiders with the world', () => {
    const { night, coin, fallen, standing } = drawnOrder('moss', LAND_AT);
    expect(fallen).toBeGreaterThan(-1);
    expect(coin).toBeGreaterThan(fallen);
    expect(standing).toBeGreaterThan(coin);
    expect(night).toBeGreaterThan(standing);
  });

  it('hides the water in front of the road while it is pitch black', () => {
    const { view } = recordedView();
    const drawAt = (stateTime) => {
      const game = roadWithRaidersAndCoin('breakspin', stateTime);
      drawWorld(view.painter, { game, view, cameraX: game.camera.x });
    };

    drawAt(LAND_AT);
    expect(drawWaterBefore).not.toHaveBeenCalled();
    drawAt(WAVE_AT);
    expect(drawWaterBefore).toHaveBeenCalledOnce();
  });
});

function raidersDrawnAt(stateTime, hpBarTime = 0) {
  const { view, log } = recordedView();
  const game = roadWithRaidersAndCoin('redstorm', stateTime);
  keepMissionEnemies(view.enemySheets, game.missionIndex);
  const raider = game.fighters.find(({ state }) => state === 'idle');
  raider.hpBarTime = hpBarTime;
  log.length = 0;
  drawFighters(view.painter, { game, view, cameraX: game.camera.x });

  const { file } = ENEMY_SPRITES[raider.def.sprite];
  const tints = [...view.enemySheets.tints.frames.keys()];

  return {
    log: [...log],
    inOwnColours: log.some((call) => call.includes(`img(${file}`)),
    inInk: tints.some((key) => key.includes(`|${HERO_THEMES.redstorm.ult.ink}|`)),
  };
}

describe("the crimson screen of Red Storm's ultimate", () => {
  it('shows the raiders as shapes of ink while his cuts light up, and no other time', () => {
    expect(raidersDrawnAt(CUT_AT)).toMatchObject({ inInk: true, inOwnColours: false });
    expect(raidersDrawnAt(KNEEL_AT)).toMatchObject({ inInk: false, inOwnColours: true });
  });

  it('hides their health bars with the rest of the world', () => {
    expect(raidersDrawnAt(CUT_AT, 60).log).toEqual(raidersDrawnAt(CUT_AT).log);
    expect(raidersDrawnAt(KNEEL_AT, 60).log).not.toEqual(raidersDrawnAt(KNEEL_AT).log);
  });
});
