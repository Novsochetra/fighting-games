import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { drawVignette } from '../../../../src/render/overlays/vignette.js';
import { washOf } from '../../../../src/sim/combat/hurt-wash.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const WEIGHED = MISSIONS.findIndex(({ hurtWash }) => hurtWash);
const PLAIN = 0;

function gradientsOf(fields) {
  const { context, log } = createRecordingContext({});
  const game = {
    mode: 'play',
    tickCount: 0,
    hurtFlash: 0,
    settings: { flash: true },
    player: { hp: 100, maxHp: 100 },
    ...fields,
  };
  drawVignette({ context }, game, { vignettes: {} });

  return log
    .filter((call) => call.startsWith('createRadialGradient'))
    .map((call) => Number(call.split(',')[2]));
}

const afterBlow = (missionIndex, damage) =>
  gradientsOf({ missionIndex, hurtFlash: 14, hurtWash: washOf({ missionIndex }, damage) });

describe('the red of a hurt hero', () => {
  it('washes the whole picture at any blow on a road that does not weigh them', () => {
    expect(afterBlow(PLAIN, 7)).toEqual([VIEW_HEIGHT * 0.35]);
    expect(afterBlow(PLAIN, 20)).toEqual([VIEW_HEIGHT * 0.35]);
  });

  it('follows the blow where the road weighs it: its edge, half the way in, the whole picture', () => {
    const [light] = afterBlow(WEIGHED, 7);
    const [middling] = afterBlow(WEIGHED, 12);

    expect(light).toBeGreaterThan(VIEW_HEIGHT / 2);
    expect(light).toBeLessThan(VIEW_WIDTH / 2);
    expect(middling).toBeLessThan(light);
    expect(afterBlow(WEIGHED, 15)).toEqual([VIEW_HEIGHT * 0.35]);
  });

  it('leaves the middle of such a road clear while he is low on health', () => {
    const player = { hp: 20, maxHp: 100 };

    expect(gradientsOf({ missionIndex: PLAIN, player })).toEqual([VIEW_HEIGHT * 0.35]);
    expect(gradientsOf({ missionIndex: WEIGHED, player })[0]).toBeGreaterThan(VIEW_HEIGHT / 2);
  });
});
