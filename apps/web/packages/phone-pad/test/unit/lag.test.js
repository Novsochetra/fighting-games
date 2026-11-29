import { describe, expect, it } from 'vitest';
import { createLagMeter } from '../../src/lag.js';

describe('the lag of a phone’s direct link', () => {
  it('has nothing to say before a ping comes back', () => {
    expect(createLagMeter().reading()).toBeNull();
  });

  it('reads half the trip, as the usual and the worst of the last pings', () => {
    const meter = createLagMeter();
    [10, 12, 14, 60, 16].forEach((trip) => meter.heard(1000, 1000 + trip));

    expect(meter.reading()).toEqual({ usual: 7, worst: 30 });
  });

  it('keeps only the last ten pings', () => {
    const meter = createLagMeter();
    meter.heard(0, 400);
    for (let i = 0; i < 10; i++) {
      meter.heard(1000, 1020);
    }

    expect(meter.reading()).toEqual({ usual: 10, worst: 10 });
  });

  it('takes no trip that ends before it began, and forgets all once cleared', () => {
    const meter = createLagMeter();
    meter.heard(1000, 900);

    expect(meter.reading()).toBeNull();

    meter.heard(1000, 1010);
    meter.clear();

    expect(meter.reading()).toBeNull();
  });
});
