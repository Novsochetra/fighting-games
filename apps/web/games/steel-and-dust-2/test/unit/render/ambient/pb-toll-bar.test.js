import { describe, expect, it } from 'vitest';
import { RIVER_AIR } from '../../../../src/data/backdrops/phnom-banan-air-river.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import {
  drawPbTollBar,
  sinceWon,
  tollFrame,
} from '../../../../src/render/scene/ambient/pb-toll-bar.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const missionIndex = MISSIONS.findIndex(({ theme }) => theme === 'phnomBanan');
const [river] = MISSIONS[missionIndex].zones;
const bar = RIVER_AIR.ambient.find(({ kind }) => kind === 'pbTollBar');
const sprites = picturesOf(Object.fromEntries(bar.frames.map((name) => [name, [112, 102]])));

const gameAt = (zoneIndex, goArrowTime) => ({ missionIndex, goArrowTime, stage: { zoneIndex } });

function drawnAt(game) {
  const recorder = pictureRecorder();
  drawPbTollBar(recorder.painter, {
    effect: bar,
    game,
    cameraX: 768,
    zoneLeft: river.left,
    sprites,
  });

  return recorder.drawn[0];
}

describe("the raiders' toll bar on the Riverbank", () => {
  it('lies across the way while they hold it', () => {
    expect(sinceWon(gameAt(0, 0), river.left)).toBeNull();
    expect(drawnAt(gameAt(0, 0)).name).toBe(bar.frames[0]);
  });

  it('swings up from the moment their camp has fallen, one picture after another', () => {
    const shown = [200, 194, 188, 182].map((left) => drawnAt(gameAt(1, left)).name);

    expect(shown).toEqual(bar.frames.slice(0, 4));
  });

  it('stays up for the rest of the road', () => {
    expect(tollFrame(bar, sinceWon(gameAt(1, 0), river.left))).toBe(bar.frames.at(-1));
    expect(tollFrame(bar, sinceWon(gameAt(3, 200), river.left))).toBeDefined();
  });

  it('stands on the head of the bridge, before the zone ends', () => {
    const { x, y } = drawnAt(gameAt(0, 0));

    expect(x).toBe(bar.x - 768);
    expect(y + 102).toBe(bar.foot);
    expect(bar.x).toBeLessThan(river.right - river.left);
  });

  it('is not drawn without a game around it', () => {
    expect(sinceWon(null, river.left)).toBeNull();
  });
});
