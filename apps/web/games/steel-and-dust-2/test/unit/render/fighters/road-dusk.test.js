import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { drawRoadDusk } from '../../../../src/render/fighters/road-dusk.js';
import { COURT } from '../../../support/yeak-game.js';

const zones = MISSIONS[COURT].zones;
const zoneIndex = zones.length - 1;
const churning = { bossUltimate: true, startup: 70, active: 134 };

function duskFor({ move = churning, moveTime = 10, roadDusk = 'dusk' }) {
  const drawn = [];
  const context = { globalAlpha: 1 };
  context.drawImage = (image, ...box) => drawn.push({ image, box, alpha: context.globalAlpha });
  const painter = { context, alpha: (value) => (context.globalAlpha = value) };
  const zoneScenes = {
    byName: { court: { roadDusk } },
    fx: { dusk: { ready: true, image: { width: 768, height: 300 } } },
  };
  const game = { missionIndex: COURT, stage: { zoneIndex } };
  const view = { backdrops: { phnomDa: { zoneScenes } } };
  drawRoadDusk(painter, { game, view, fighter: { state: 'attack', move, moveTime } });

  return drawn;
}

describe('the road under a wading boss whose ultimate dims the world', () => {
  it('darkens by half as much as the sky behind him, over the whole screen', () => {
    const [dusk, ...rest] = duskFor({});

    expect(rest).toEqual([]);
    expect(dusk.box).toEqual([zones[zoneIndex].left, 0, 384, 150]);
    expect(dusk.alpha).toBe(0.25);
    expect(duskFor({ moveTime: 90 })[0].alpha).toBe(0.15);
  });

  it('stays as it is for his other moves, and where a scene has no picture of it', () => {
    expect(duskFor({ move: { startup: 20 } })).toEqual([]);
    expect(duskFor({ roadDusk: null })).toEqual([]);
  });
});
