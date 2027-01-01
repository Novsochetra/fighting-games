import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';

const mission = MISSIONS.find((road) => road.theme === 'banteaySreiDawn');
const village = mission.props[0];
const gate = mission.props.at(-1);

const middle = ([left, , right]) => (left + right) / 2;

describe("the gates of Banteay Srei's dawn road", () => {
  it('opens in the side wall the hero comes to, its steps before the doorway', () => {
    const { doorway, width } = PROP_SPRITES[gate.kind];

    expect(gate.kind).toBe('banteaySreiDawnDoor');
    expect(middle(doorway.opening)).toBeLessThan(width / 2);
    expect(doorway.steps[0]).toBeLessThan(doorway.opening[0]);
  });

  it('lets the hero out of the village on the side the road goes', () => {
    const { doorway, width } = PROP_SPRITES[village.kind];

    expect(village.kind).toBe('banteaySreiVillageDoorOut');
    expect(middle(doorway.opening)).toBeGreaterThan(width / 2);
    expect(doorway.steps[0]).toBeGreaterThan(doorway.opening[2]);
  });

  it('stands on the paved end of the platform with its whole foot, under the top of the screen', () => {
    const { feetX, feetY } = PROP_SPRITES[gate.kind];
    const foot = Math.floor(gate.x - feetX / RENDER_SCALE);

    expect(gate.y - feetY / RENDER_SCALE).toBeGreaterThanOrEqual(0);
    for (let x = foot; x < mission.length; x++) {
      expect(groundAt(mission.terrain, x), `column ${x}`).toBe(gate.y);
    }
  });
});
