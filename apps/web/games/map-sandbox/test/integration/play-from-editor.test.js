import { describe, expect, it } from 'vitest';
import { readMarks } from '../../../../packages/map/src/play-marks.js';
import { testPlayPorts } from '../../../../packages/map-editor/src/play-start.js';
import { MAPS } from '../../src/data/maps/index.js';
import { createWorld } from '../../src/sim/create-world.js';
import { step } from '../../src/sim/step.js';

describe('playing the meadow from the map editor', () => {
  it("runs into the first pit and marks the fall for the editor's heat map", () => {
    const values = new Map();
    const storage = {
      getItem: (key) => values.get(key) ?? null,
      setItem: (key, value) => values.set(key, value),
    };
    const io = testPlayPorts(storage, 'map-sandbox');
    const world = createWorld(MAPS[0], { index: 0, startX: 280, io });

    for (let i = 0; i < 120; i++) {
      step(world, { left: false, right: true, jump: false });
    }

    const [mark] = readMarks(storage, 'map-sandbox');
    expect(mark).toMatchObject({ map: 0, kind: 'death', y: 192 });
    expect(mark.x).toBeGreaterThanOrEqual(320);
    expect(mark.x).toBeLessThan(368);
  });
});
