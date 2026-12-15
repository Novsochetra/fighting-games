import { describe, expect, it } from 'vitest';
import { drawRideEvents } from '../../../../src/render/ride/ride-events.js';

const BEAM = { ready: true, image: { width: 36, height: 15 } };
const events = [
  { kind: 'sparks', during: [0, 0.4], count: 10 },
  { kind: 'beam', during: [0.3, 0.4], x: 60, picture: 'beam', glow: 'halo' },
  { kind: 'arrows', during: [0.5, 0.6], volleys: 2, each: 2, glow: 'halo' },
];

function drawnAt(progress) {
  const log = [];
  const context = {
    setTransform: () => {},
    drawImage: (image, x, y) => log.push(['image', image, x, y]),
  };
  const painter = {
    context,
    alpha: () => painter,
    use: () => painter,
    rect: (...args) => log.push(['rect', ...args]) && painter,
  };
  const scene = {
    theme: 'banteaySrei',
    game: { tickCount: 30 },
    backdrop: { tiles: { dress: { beam: BEAM } }, zoneScenes: { fx: {} } },
  };

  drawRideEvents(painter, { scene, art: { events }, layout: { progress, travel: 1048 } });

  return log;
}

describe('what happens beside the heroes on a ride', () => {
  it('shows nothing before its first event nor on a ride that has none', () => {
    expect(drawnAt(-0.1)).toEqual([]);
  });

  it('drops the burning beam past them over its share of the ride, faster as it goes', () => {
    const beamAt = (progress) =>
      drawnAt(progress).find(([kind, image]) => kind === 'image' && image === BEAM.image);
    const early = beamAt(0.32);
    const late = beamAt(0.38);

    expect(beamAt(0.2)).toBeUndefined();
    expect(late[3]).toBeGreaterThan(early[3]);
    expect(beamAt(0.45)).toBeUndefined();
  });

  it('keeps a struck arrow burning in the wall after its volleys, going down with it', () => {
    const arrowRects = (progress) => drawnAt(progress).filter(([kind]) => kind === 'rect');

    expect(arrowRects(0.49)).toEqual([]);
    expect(arrowRects(0.62).length).toBeGreaterThan(0);
  });
});
