import { describe, expect, it } from 'vitest';
import { BOSS_WATER } from '../../../../src/data/backdrops/neak-pean-air-island-life.js';
import { drawNpIsland } from '../../../../src/render/scene/ambient/np-island/index.js';
import { COMES_ABOUT } from '../../../../src/sim/bosses/false-naga-swim.js';
import { ISLAND, itIsUp } from '../../../support/false-naga-game.js';
import { recordingPainter } from '../fx/fx-recorder.js';

const effect = BOSS_WATER.find(({ part }) => part === 'deepLight');
const pictureOf = (name) => ({ ready: true, image: { recordingId: () => name } });
const sprites = Object.fromEntries(effect.frames.map((name) => [name, pictureOf(name)]));

function drawnOver(swim) {
  const { game, boss } = itIsUp();
  boss.pool.swim = swim && {
    x: boss.x,
    down: 0,
    facing: 1,
    turned: COMES_ABOUT,
    time: 40,
    ...swim,
  };
  const { painter, log } = recordingPainter();
  const scene = { effect, game, tick: 0, cameraX: ISLAND.left, zoneLeft: 0, sprites, colors: {} };
  drawNpIsland(painter, scene);

  return log.filter((entry) => entry.startsWith('drawImage'));
}

describe('the light of the False Naga in the deep', () => {
  it('is drawn over the water for as long as the dark shape swims under it', () => {
    expect(drawnOver({})).toEqual([expect.stringContaining('is-deep-light')]);
    expect(drawnOver(null)).toEqual([]);
  });

  it('comes about as the shape does', () => {
    expect(drawnOver({ turned: 0 })).toEqual([expect.stringContaining('is-turn-light')]);
  });
});
