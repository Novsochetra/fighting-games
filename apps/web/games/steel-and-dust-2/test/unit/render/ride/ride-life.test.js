import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawRideLife, drawUnderRiders } from '../../../../src/render/ride/ride-life.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const ride = {
  kind: 'fall',
  time: 30,
  brace: 20,
  length: 200,
  from: { floor: 120, screenX: 100, cameraX: 0 },
  to: { floor: 160, screenX: 100, cameraX: 0 },
  carrier: { x: 100, width: 64 },
};
const colors = { dust: '#cba', core: '#fff', glow: '#ffd', wash: '#345' };

function lightened(art) {
  const { context, log } = createRecordingContext(null);
  drawRideLife(createPainter(context), { scene: {}, ride, art, progress: 0.1, colors });

  return log.includes('globalCompositeOperation=lighter');
}

function daylightRects(progress, art) {
  const { context, log } = createRecordingContext(null);
  const lift = { ...ride, kind: 'lift' };
  const scene = { game: { stage: { zoneIndex: 0 } }, mission: { zones: [] }, backdrop: {} };
  drawRideLife(createPainter(context), { scene, ride: lift, art, progress, colors });
  const from = log.indexOf('globalCompositeOperation=lighter');

  return from < 0 ? [] : log.slice(from).filter((line) => line.startsWith('fillRect'));
}

describe('the daylight over the top of a lift that nears its roof', () => {
  const OPEN = { daylight: [0.8, 0.9] };

  it('breaks its rows into a checker', () => {
    expect(daylightRects(0.95, null).length).toBeGreaterThan(1000);
  });

  it('is laid in whole rows by one that comes out under open sky, where a checker shows as dots', () => {
    const rows = daylightRects(0.8, OPEN);

    expect(rows.length).toBeGreaterThan(0);
    expect(rows.length).toBeLessThan(40);
  });

  it('is gone before that one lands, so nothing goes out at once as it does', () => {
    expect(daylightRects(0.9, OPEN)).toEqual([]);
    expect(daylightRects(1, OPEN)).toEqual([]);
  });
});

describe("the hole's daylight over a fall", () => {
  it('follows the fallers unless the ride art lights its own landing', () => {
    expect(lightened(null)).toBe(true);
    expect(lightened({ holeLight: false })).toBe(false);
  });
});

describe('the dust that goes up past the fallers', () => {
  const dustOf = (art) => {
    const { context, log } = createRecordingContext(null);
    drawRideLife(createPainter(context), { scene: {}, ride, art, progress: 0.9, colors });

    return log
      .filter((line) => line.startsWith('fillRect'))
      .map((line) => line.match(/-?[\d.]+/g).map(Number));
  };
  const tallest = (rects) => Math.max(...rects.map((rect) => rect.at(-1)));

  it('is drawn as streaks', () => {
    expect(dustOf(null)).toHaveLength(6);
    expect(tallest(dustOf(null))).toBeGreaterThanOrEqual(10);
  });

  it('is short grains, none of them a stick, where the ride art asks for that', () => {
    expect(dustOf({ grains: true }).length).toBeGreaterThan(12);
    expect(tallest(dustOf({ grains: true }))).toBeLessThanOrEqual(3);
  });
});

describe("a lift's own light", () => {
  const rising = {
    ...ride,
    kind: 'lift',
    length: 100,
    time: 90,
  };
  const lift = (art) => {
    const { context, log } = createRecordingContext(null);
    const look = { ride: rising, art, progress: 0.9, colors: { ...colors, dawn: '#abcdef' } };
    const scene = {
      game: { stage: { zoneIndex: 0 }, tickCount: 0 },
      mission: { zones: [{}, {}] },
      backdrop: {},
    };
    drawRideLife(createPainter(context), { scene, ...look });
    drawUnderRiders(createPainter(context), look);

    return log;
  };

  it('is the lotus glowing on its deck and trailing motes, unless its art asks for none', () => {
    expect(lift(null)).toContain('fillStyle=#ffd');
    expect(lift({ lotus: false })).not.toContain('fillStyle=#ffd');
  });

  it('comes down from the top as daylight, unless its art asks for none', () => {
    expect(lift({ lotus: false })).toContain('fillStyle=#fff');
    expect(lift({ lotus: false, daylight: false })).not.toContain('fillStyle=#fff');
  });

  it('comes down in the ride color its art names', () => {
    const named = lift({ lotus: false, daylight: 'dawn' });

    expect(named).toContain('fillStyle=#abcdef');
    expect(named).not.toContain('fillStyle=#fff');
  });

  it('stays away where its art has none, as its own painted sky comes down', () => {
    expect(lift({ lotus: false, daylight: false })).not.toContain('fillStyle=#fff');
  });
});
