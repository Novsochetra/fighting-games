import { describe, expect, it } from 'vitest';
import { statueInks } from '../../../../src/render/fighters/statue-inks.js';

describe('statueInks', () => {
  it('cools as the shadow grows old, in inks named after the hero', () => {
    const fresh = statueInks('bokator', { life: 9 });
    const cooled = statueInks('bokator', { life: 6 });
    expect(fresh.id).toBe('bokatorFresh');
    expect(cooled.id).toBe('bokatorCooled');
  });

  // the tinted copies are kept by the inks' id: a new set for every shadow would paint one each frame
  it('gives the same inks each time', () => {
    expect(statueInks('bokator', { life: 9 })).toBe(statueInks('bokator', { life: 8 }));
  });
});
