import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { drawBomb } from '../../../../src/render/fx/enemy-shots.js';
import { drawProjectiles } from '../../../../src/render/fx/hazards.js';
import { drawLandingMark } from '../../../../src/render/fx/landing-mark.js';
import { fireTongues } from '../../../../src/render/fx/patch-fire.js';
import { shotSurface } from '../../../../src/render/fx/shot-surface.js';
import { createTintCache } from '../../../../src/render/fighters/tint.js';
import { floodedTerrain, rowAt } from '../../../support/flood-game.js';
import { recordingPainter } from './fx-recorder.js';

// a ledge at 120 that ends at 100, over a road at 184
const overEdge = (x, from) => (x < 100 && from <= 120 ? 120 : 184);
const flat = () => 184;

const sheetsOf = (...names) => ({
  ready: Object.fromEntries(names.map((name) => [name, true])),
  images: Object.fromEntries(names.map((name) => [name, { recordingId: () => name }])),
  tints: createTintCache(() => null),
});

const imagesIn = (log) =>
  log
    .filter((line) => line.startsWith('drawImage('))
    .map((line) => line.slice('drawImage('.length).split(',')[0]);

describe('the fire a broken pot leaves', () => {
  it('burns on its ledge alone and never hangs past the end of it', () => {
    const tongues = fireTongues({ x: 94, y: 120, time: 30 }, overEdge);

    expect(tongues.length).toBeGreaterThan(1);
    expect(tongues.every(({ x, y }) => y === 120 && x <= 94)).toBe(true);
  });

  it('is low as it catches, tall in the middle, and goes out tongue by tongue', () => {
    const at = (time) => fireTongues({ x: 200, y: 184, time }, flat);
    const isTall = ({ frame }) => frame < 4;

    expect(at(2).some(isTall)).toBe(false);
    expect(at(40).some(isTall)).toBe(true);
    expect(at(90).some(isTall)).toBe(false);
    expect(at(104).filter(({ burns }) => burns).length).toBeLessThan(at(40).length);
  });

  it('stays on a floating deck that has risen a little under it', () => {
    const risen = (x, from) => (from <= 117 ? 117 : 184);
    const tongues = fireTongues({ x: 200, y: 120, time: 30 }, risen);

    expect(tongues.length).toBeGreaterThan(1);
    expect(tongues.every(({ y }) => y === 117)).toBe(true);
  });

  it('stands across the steps of a stair too narrow for it', () => {
    const stair = (x) => 184 - Math.floor(x / 6) * 3;
    const tongues = fireTongues({ x: 200, y: stair(200), time: 30 }, stair);

    expect(tongues.length).toBeGreaterThan(1);
    expect(tongues.every(({ x, y }) => y === stair(x))).toBe(true);
  });

  it('lies on the water of a flood, not on the bed under it', () => {
    expect(shotSurface(floodedTerrain(4))(100, 0)).toBe(rowAt(4));
    expect(shotSurface(floodedTerrain(-40))(100, 0)).toBe(rowAt(0));
  });

  it('is drawn in tongues over embers on a road with a look of its own', () => {
    const { painter, log } = recordingPainter();
    const fire = { kind: 'fire', x: 200, y: 184, time: 40, direction: 1, look: 'pk' };
    const sheets = sheetsOf('pkFlame', 'pkEmber', 'blaze');
    drawProjectiles(painter, [fire], sheets, { surfaceAt: flat });

    expect(new Set(imagesIn(log))).toEqual(new Set(['pkEmber', 'pkFlame']));
  });
});

describe('a fire pot in the air', () => {
  const pot = { x: 200, y: 90, time: 5, direction: -1 };
  const drawn = (bomb) => {
    const { painter, log } = recordingPainter();
    drawBomb(painter, bomb, sheetsOf('pkPot'));

    return imagesIn(log);
  };

  it("is the bomber's own pot on a road with strips of its own, and the old one elsewhere", () => {
    expect(drawn({ ...pot, look: 'pk' })).toEqual(['pkPot']);
    expect(drawn(pot)).toEqual([]);
  });
});

describe('a thrown knife in the air', () => {
  const knife = { kind: 'knife', x: 200, y: 90, time: 5, direction: -1, side: 'enemy' };
  const drawn = (shot) => {
    const { painter, log } = recordingPainter();
    drawProjectiles(painter, [shot], sheetsOf('npKnife'), { surfaceAt: flat });

    return imagesIn(log);
  };

  it('is painted on the road that has one of its own, and the old one elsewhere', () => {
    expect(drawn({ ...knife, look: 'npKnife' })).toEqual(['npKnife']);
    expect(drawn(knife)).toEqual([]);
  });
});

describe('the mark of a stone that comes down', () => {
  it('is cut to the ledge the stone will hit', () => {
    const { painter, log } = recordingPainter();
    const stone = { x: 94, y: 60, floor: 120, time: 4 };
    drawLandingMark(painter, stone, sheetsOf('pkMark'), { surfaceAt: overEdge });
    const clips = log.filter((line) => line.startsWith('rect(')).map((line) => line.slice(5, -1));
    const [from, , width] = clips[0].split(',').map(Number);

    expect(from).toBe(94 - FX_SPRITES.pkMark.anchorX);
    expect(from + width).toBe(100);
  });
});
