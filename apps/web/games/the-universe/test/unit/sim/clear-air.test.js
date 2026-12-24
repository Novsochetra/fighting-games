import { describe, expect, it } from 'vitest';
import { clearness, murkOf } from '../../../src/sim/clear-air.js';

const FAIR = { fog: 0, dust: 0, rain: 0, storm: 0 };
const EARTHLY = { press: 1.3 };
const CRUSHING = { press: 20 };

describe('the air a player looks through', () => {
  it('is fully clear in fair weather under earthly air', () => {
    expect(clearness(EARTHLY, murkOf(FAIR))).toBe(1);
  });

  it('stays murky under a crushing sky', () => {
    expect(clearness(CRUSHING, murkOf(FAIR))).toBeCloseTo(0.2);
  });

  it('closes in with fog and dust, and only a little with rain', () => {
    expect(clearness(EARTHLY, murkOf({ ...FAIR, fog: 1 }))).toBe(0);
    expect(clearness(EARTHLY, murkOf({ ...FAIR, dust: 1 }))).toBe(0);
    expect(clearness(EARTHLY, murkOf({ ...FAIR, rain: 1 }))).toBeGreaterThan(0.6);
  });
});
