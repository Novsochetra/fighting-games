import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { drawOffscreenArrows } from '../../../../src/render/hud/alerts.js';
import { HUD_BOTTOM } from '../../../../src/render/hud/top-bar.js';
import { drawnRects, recordingPainter } from '../fx/fx-recorder.js';

function arrowsFor(fields, missionIndex = 0) {
  const { painter, log } = recordingPainter();
  const raider = { side: 'enemy', state: 'walk', x: 900, y: 184, scale: 1, def: {}, ...fields };
  drawOffscreenArrows(painter, {
    missionIndex,
    device: {},
    mode: 'play',
    tickCount: 8,
    camera: { x: 0 },
    fighters: [raider],
  });

  return drawnRects(log);
}

describe("the arrows at the screen's edge", () => {
  it('point to a raider on his way in, not to one who waits at his post', () => {
    expect(arrowsFor({}).length).toBeGreaterThan(0);
    expect(arrowsFor({ posted: { zone: 1, wave: 0 } })).toEqual([]);
  });

  it('stay under the panels on a road whose words keep clear of them, for one high over it', () => {
    const outlined = MISSIONS.findIndex((mission) => mission.outlinedWords);
    const topOf = (missionIndex) =>
      Math.min(...arrowsFor({ y: 20 }, missionIndex).map(({ y }) => y));

    expect(topOf(outlined)).toBeGreaterThan(HUD_BOTTOM);
    expect(topOf(0)).toBe(37);
  });
});
