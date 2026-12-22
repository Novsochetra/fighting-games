import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { afterEach, describe, expect, it } from 'vitest';
import { openRoad } from '../../../src/boot/open-road.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { missionCount, openWholeRoad, RELEASED } from '../../../src/data/missions/road.js';

const TOUR = readFileSync(join(import.meta.dirname, '../../../dev/tour/index.html'), 'utf8');

afterEach(openWholeRoad);

describe('the road the page opens', () => {
  it.each(['', '?source=pwa', '?missions=some'])('is the released one at "%s"', (search) => {
    openRoad({ search });
    expect(missionCount()).toBe(RELEASED.length);
  });

  it("is every mission in the map tour's frame", () => {
    const [, search] = /<iframe id="game" src="[^"?]*([^"]*)"/.exec(TOUR);
    openRoad({ search });
    expect(missionCount()).toBe(MISSIONS.length);
  });
});
