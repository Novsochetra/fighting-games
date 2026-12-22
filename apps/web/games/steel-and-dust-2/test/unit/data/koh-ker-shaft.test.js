import { describe, expect, it } from 'vitest';
import { wall } from '../../../src/data/backdrops/koh-ker-shaft.js';

describe('the pyramid wall a Koh Ker lift climbs', () => {
  const layers = wall(['shaft-low', 'shaft-high'], -120);

  it('stacks one copy of each stone over the last, 410 px apart, from its `from`', () => {
    expect(
      layers.filter((layer) => layer.name.startsWith('shaft-low') || layer.name === 'shaft-high'),
    ).toEqual([
      { name: 'shaft-low', from: -120, x: 154 },
      { name: 'shaft-high', from: 290, x: 154 },
    ]);
  });

  it("runs corner stones of each copy's own stone down its open left edge", () => {
    expect(layers.filter((layer) => layer.name.startsWith('shaft-corner'))).toEqual([
      { name: 'shaft-corner-tier', from: -120, x: 134 },
      { name: 'shaft-corner-top', from: 290, x: 134 },
    ]);
  });

  it('lays the lip of the stone above at each join, 11 px under it', () => {
    expect(layers.filter((layer) => layer.name.startsWith('shaft-lip'))).toEqual([
      { name: 'shaft-lip-top', from: 279, x: 151 },
    ]);
  });
});
