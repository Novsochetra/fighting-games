import { describe, expect, it } from 'vitest';
import { LOOT_COLORS } from '../../../src/art/loot-colors.js';
import { CHEST_TIMING } from '../../../src/data/loot.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createPainter } from '../../../src/render/painter.js';
import { drawChests } from '../../../src/render/scene/loot-chest.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const terrain = { heights: Array(400).fill(184), platforms: [] };
const chest = { x: 200, y: 184, time: CHEST_TIMING.openAt + 20, landedAt: 0, frame: 0 };

function isLightDrawn(boss) {
  const { context, log } = createRecordingContext(null);
  drawChests(createPainter(context), {
    game: { boss, chests: [chest], terrain },
    sheets: { ready: {} },
  });

  return log.includes(`fillStyle=${LOOT_COLORS.glow}`);
}

// the file of the picture the chest is drawn from on a mission
function chestPictureOn(missionIndex) {
  const { context, log } = createRecordingContext(null);
  const image = (name) => ({ recordingId: () => name });
  drawChests(createPainter(context), {
    game: { boss: null, chests: [{ ...chest, time: 0 }], terrain, missionIndex },
    sheets: {
      ready: { chest: true, pkChest: true },
      images: { chest: image('chest'), pkChest: image('pkChest') },
    },
  });

  return log.find((line) => line.startsWith('drawImage')).match(/\w*[cC]hest/)[0];
}

describe('the chest a boss leaves', () => {
  it('is seen from the front on the road to Preah Khan and nowhere else', () => {
    const own = MISSIONS.map((_, index) => chestPictureOn(index));

    expect(own.filter((name) => name !== 'chest')).toEqual(['pkChest']);
    expect(MISSIONS[own.indexOf('pkChest')].theme).toBe('preahKhan');
  });
});

describe("an open chest's light", () => {
  it('stands over it beside a boss who is beaten, or yields and leaves his loot at once', () => {
    expect(isLightDrawn(null)).toBe(true);
    expect(isLightDrawn({ def: { yields: { still: 90 } }, yielding: { phase: 'rest' } })).toBe(
      true,
    );
  });

  it('is not there beside one who is stone by the time it comes up', () => {
    const boss = { def: { yields: { holdsLoot: true } }, yielding: { phase: 'rest' } };

    expect(isLightDrawn(boss)).toBe(false);
  });
});
