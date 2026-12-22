import { describe, expect, it } from 'vitest';
import { drawLive } from '../../../../src/render/tiles/tile-live.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const frame = (name) => ({ ready: true, image: { name, width: 40, height: 38 } });
const egret = (extra = {}) => ({
  art: {
    image: frame('stand').image,
    frames: ['stand', 'stoop', 'leap', 'up', 'down'].map(frame),
    period: 5,
    flees: { rests: 2, restPeriod: 16, wings: 2, speed: 2, rise: 3, ticks: 80 },
    ...extra,
  },
  left: 100,
  top: 120,
});
const falling = (since, from = 40, to = 180) => ({ tick: 0, falls: [{ from, to, since }] });

function drawnWith(piece, look) {
  const { painter, drawn } = pictureRecorder();
  // two numbers are a picture's own place, as tiles lay it
  const drawImage = (image, x, y) => drawn.push([image.name, x, y]);
  drawLive({ ...painter.context, drawImage }, { live: [piece], look });

  return drawn[0];
}

describe('a bird where a tower will land', () => {
  it('rests while everything stands, or while something falls elsewhere', () => {
    expect(drawnWith(egret(), { tick: 0 })).toEqual(['stand', 100, 120]);
    expect(drawnWith(egret(), { tick: 16, falls: [] })).toEqual(['stoop', 100, 120]);
    expect(drawnWith(egret(), falling(30, 400, 500))).toEqual(['stand', 100, 120]);
  });

  it('leaps where it stands the moment the tower gives way', () => {
    expect(drawnWith(egret(), falling(0))).toEqual(['leap', 100, 120]);
  });

  it('is up the road and over the fall before the tower is half way down', () => {
    const [name, x, y] = drawnWith(egret(), falling(46));

    expect(['up', 'down']).toContain(name);
    expect(x - 100).toBeGreaterThan(50);
    expect(120 - y).toBeGreaterThan(70);
  });

  it('is not seen there again while the tower lies on its place', () => {
    expect(drawnWith(egret(), falling(80))).toBeUndefined();
    expect(drawnWith(egret(), falling(5000))).toBeUndefined();
  });

  it('goes on wandering about its spot as it flies, if it hangs on its wings', () => {
    const still = drawnWith(egret(), falling(20));
    const hover = { reach: [9, 9], period: 40 };
    const places = [0, 7, 14, 21].map((tick) =>
      drawnWith(egret({ hover }), { ...falling(20), tick }).slice(1),
    );

    expect(new Set(places.map(String)).size).toBeGreaterThan(1);
    places.forEach(([x]) => expect(Math.abs(x - still[1])).toBeLessThanOrEqual(9));
  });
});
