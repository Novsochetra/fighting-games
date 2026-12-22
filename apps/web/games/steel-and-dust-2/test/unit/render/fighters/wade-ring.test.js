import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { waterBehind } from '../../../../src/data/missions/floods.js';
import {
  cutByWater,
  drawRingAhead,
  drawRingBehind,
} from '../../../../src/render/fighters/wade-ring.js';
import { standOf } from '../../../../src/render/fighters/wading.js';
import { boundsOf, drawnRects, offGrid, recordingPainter } from '../fx/fx-recorder.js';

const def = ENEMY_TYPES.yeak;
const ROAD = 152;
const LINE = 143;
const floods = [{ from: 0, to: 900, level: 200, behind: LINE, zone: 0, joined: {} }];
const boss = (fields = {}) => ({ x: 200, y: ROAD, facing: -1, def, ...fields });

describe("where the gold water at the road's back takes a wader", () => {
  it('is its own row, over the road, till the flood stands higher', () => {
    expect(standOf({ floods }, boss())).toMatchObject({ line: LINE, over: ROAD + 14 });

    const risen = [{ ...floods[0], level: LINE - 4 }];
    expect(standOf({ floods: risen }, boss())).toMatchObject({ line: LINE - 4, over: LINE - 4 });
  });

  it("is there at the Tower's Court, a hand over its paving, and on no other road", () => {
    const court = MISSIONS.flatMap(({ zones }) => zones).filter(({ flood }) => flood?.behind);
    expect(court.map(({ boss: kind }) => kind)).toEqual(['yeak']);
    expect(ROAD - court[0].flood.behind).toBeGreaterThan(4);
    expect(waterBehind({}, 100)).toBeNull();
  });
});

describe('the ring he stands in', () => {
  const stand = { x: 200.4, line: LINE, over: ROAD + 14, half: 34 };
  const ringOf = (draw, fields = {}) => {
    const { painter, log } = recordingPainter();
    draw(painter, { fighter: boss(fields), stand, tick: 40 });

    return drawnRects(log);
  };

  it('cuts him off round his waist, but not the arms he reaches out over the road', () => {
    const cuts = [];
    const context = { rect: (x, y, width, height) => cuts.push({ x, foot: y + height }) };
    cutByWater(context, stand, { reach: 200, tall: 400 });

    expect(cuts.find(({ x }) => x === 0).foot).toBe(stand.over);
    expect(cuts.find(({ x }) => x === 200).foot).toBeGreaterThan(LINE);
    expect(cuts.find(({ x }) => x === 200 - 34).foot).toBe(LINE);
  });

  it('lies behind him over the line and before him under it, all of it off the paving', () => {
    const behind = ringOf(drawRingBehind);
    const ahead = ringOf(drawRingAhead);

    expect(offGrid([...behind, ...ahead])).toEqual([]);
    expect(boundsOf(behind).bottom).toBeLessThanOrEqual(LINE + 1);
    expect(boundsOf(ahead).top).toBeGreaterThanOrEqual(LINE - 1);
    expect(boundsOf(ahead).bottom).toBeLessThanOrEqual(ROAD);
  });

  it('is not there yet while he is under the water, and trails off behind him as he wades', () => {
    const under = { surfacing: def.surfaces.ticks };
    expect([...ringOf(drawRingBehind, under), ...ringOf(drawRingAhead, under)]).toEqual([]);

    const still = ringOf(drawRingAhead, { state: 'idle' });
    const wading = ringOf(drawRingAhead, { state: 'walk', walkDirection: 1 });
    expect(wading.length).toBeGreaterThan(still.length);
  });
});
