import { describe, expect, it } from 'vitest';
import { GALLOP_VIEW } from '../../../../src/data/gallop-run.js';
import { gallopView, landingView } from '../../../../src/sim/gallop/view.js';

const MOORING = 3000;

const rideAt = (x, places) => {
  const [player, partner = null] = places.map((offset) => ({ x: x + offset, state: 'idle' }));

  return {
    ...{ player, partner },
    gallop: { horse: { mode: 'pulling' } },
    boats: [{ run: true, sailing: true, x, width: 192, mooring: MOORING }],
  };
};

const viewsTo = (places) =>
  Array.from({ length: 151 }, (_, i) => gallopView(rideAt(MOORING - 300 + i * 2 - 1, places)));

describe('the view of a ride behind Balaha', () => {
  it('keeps the raft, the rope and the horse in the picture on the open lake', () => {
    const x = MOORING - GALLOP_VIEW.landing - 200;
    expect(gallopView(rideAt(x, [100]))).toBe(x - GALLOP_VIEW.stern);
    expect(landingView(rideAt(x, [100]))).toBe(-Infinity);
  });

  it.each([[[23]], [[100]], [[180]], [[23, 180]]])(
    'goes on to the bank as the raft nears it and never turns back, heroes at %j',
    (places) => {
      const views = viewsTo(places);
      const steps = views.slice(1).map((view, i) => view - views[i]);
      expect(Math.min(...steps)).toBeGreaterThan(0);
      expect(Math.max(...steps)).toBeLessThan(6);
    },
  );

  it('rests where it was going, once the raft has landed', () => {
    const landed = rideAt(MOORING, [100]);
    expect(gallopView(landed)).toBeNull();
    expect(landingView(landed)).toBe(MOORING + GALLOP_VIEW.landed);
    expect(landingView(landed) - viewsTo([100]).at(-1)).toBeLessThan(3);
  });

  it('leaves no hero behind, but for one who is away', () => {
    const landed = rideAt(MOORING, [180, 23]);
    expect(landingView(landed)).toBeLessThan(landed.partner.x);

    landed.partner.away = true;
    expect(landingView(landed)).toBe(MOORING + GALLOP_VIEW.landed);
  });

  it('asks nothing of the camera where no raft is drawn', () => {
    const game = { player: { x: 500 }, partner: null, boats: [] };
    expect(gallopView(game)).toBeNull();
    expect(landingView(game)).toBe(-Infinity);
  });
});
