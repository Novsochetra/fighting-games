import { describe, expect, it } from 'vitest';
import { band, inWall, piers } from '../../../src/data/missions/specs/17-koh-ker-walls.js';

describe("the masonry on Koh Ker's walls", () => {
  it('lays a kerb band a piece every 32 px along its run, its foot `below` the walk line', () => {
    expect(band('top-string', [96, 176], 24)).toEqual([
      [112, 'top-string', -24],
      [144, 'top-string', -24],
      [176, 'top-string', -24],
    ]);
  });

  it("stands each pier by its height's piece, its top 6 px (or `top`) under the walk line", () => {
    expect(piers('tier-buttress', 48, [180, 280])).toEqual([
      [180, 'tier-buttress-48', -54],
      [280, 'tier-buttress-48', -54],
    ]);
    expect(piers('top-buttress', 32, [200], 2)).toEqual([[200, 'top-buttress-32', -34]]);
  });

  it('sets what sits in a wall at its offset, its foot that far below the walk line', () => {
    expect(
      inWall('top-niche', [
        [520, 40],
        [1010, 60],
      ]),
    ).toEqual([
      [520, 'top-niche', -40],
      [1010, 'top-niche', -60],
    ]);
  });
});
