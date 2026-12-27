import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, RAIDER_LANE } from '../../../../src/data/boats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBoatLanes } from '../../../../src/render/scene/boat-lanes.js';
import { isDrawnInBoat } from '../../../../src/render/scene/boat-riders.js';
import { loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { withEverySheet } from '../../../support/every-sheet.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = withEverySheet(loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const LANE = BOAT_DECK_Y - RAIDER_LANE;
const raft = { kind: 'spRaft', x: 160, y: BOAT_DECK_Y, width: 104 };

const raiderAt = (x, y = LANE) => ({ side: 'enemy', x, y, airborne: false, state: 'walk' });

function canoeWith(raiders, kind = 'spCanoe') {
  return { kind, x: 100, y: LANE, width: 72, side: -1, raiders };
}

function drawnOrder(game) {
  const { context, log } = createRecordingContext(null);
  drawBoatLanes(createPainter(context), {
    game: { tickCount: 0, ...game },
    cameraX: 0,
    boatSheets: sheets,
    lakeSheets: null,
    drawRider: (rider) => log.push(`rider ${rider.x}`),
  });

  return log.flatMap((call) => call.match(/rider \d+|sp-[a-z-]+\.png/) ?? []);
}

describe('the raiders in a canoe', () => {
  it('are drawn before its hull, and it before the raft in front of it', () => {
    const riders = [raiderAt(118), raiderAt(154)];
    const drawn = drawnOrder({ boats: [raft, canoeWith(riders)], fighters: riders });

    expect([...new Set(drawn)]).toEqual(['rider 118', 'rider 154', 'sp-canoe.png', 'sp-raft.png']);
  });

  it('are drawn on the road once they leap, and its paddle is shipped', () => {
    const rider = { ...raiderAt(130), airborne: true };
    const game = { boats: [canoeWith([rider])], fighters: [rider] };

    expect(isDrawnInBoat(game, rider)).toBe(false);
    expect(new Set(drawnOrder(game))).toEqual(new Set(['sp-canoe-empty.png']));
  });

  it('are the only ones drawn there: no hero, and nobody on an engine boat or a raft', () => {
    const [raider, onRaft] = [raiderAt(130), raiderAt(200, BOAT_DECK_Y)];
    const boats = [raft, canoeWith([raider])];

    expect(isDrawnInBoat({ boats }, raider)).toBe(true);
    expect(isDrawnInBoat({ boats }, { ...raider, side: 'player' })).toBe(false);
    expect(isDrawnInBoat({ boats }, onRaft)).toBe(false);
    expect(isDrawnInBoat({ boats: [canoeWith([raider], 'speedboat')] }, raider)).toBe(false);
    expect(isDrawnInBoat({}, raider)).toBe(false);
  });
});
