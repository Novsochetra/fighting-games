import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { NEAK_PEAN_AIR } from '../../../src/data/backdrops/neak-pean-air.js';
import {
  CURTAIN,
  CURTAIN_FALLS,
  ROOTFALL,
} from '../../../src/data/backdrops/neak-pean-air-conduit-falls.js';
import { fallOf } from '../../../src/data/backdrops/neak-pean-air-falls.js';
import { NP_WELL } from '../../../src/data/backdrops/neak-pean-well.js';
import { fxPath } from '../../../src/render/scene/ambient/fx-sprite.js';
import { pngSize } from '../../support/png-size.js';

const ASSETS = fileURLToPath(new URL('../../../assets/backdrops/', import.meta.url));
const sizeOf = (name) => pngSize(join(ASSETS, fxPath('neak-pean', name)));
const BESIDE = 24;

const loops = Object.values(NEAK_PEAN_AIR).flatMap(({ ambient }) =>
  ambient.flatMap((effect) => effect.loops ?? []),
);
const isThreads = ({ frames: [name], fall }) => fall && /cw-fall|pool-fall|rootfall/.test(name);

describe('the falls of Neak Pean', () => {
  it('hangs a fall by its left top corner, its foot four rows into the floor', () => {
    const fall = fallOf('conduit-rootfall', { x: 596, y: 51, wide: 14, to: 140 });
    const { width } = sizeOf('conduit-rootfall');

    expect(width).toBe(14);
    expect(fall.x - (width >> 1)).toBe(596);
    expect(fall.fall).toMatchObject({ to: 140, foam: { sink: 4 } });
  });

  it('has the lip as wide as its fall and the foot reaching out alike on both sides', () => {
    const falls = loops.filter(isThreads);

    expect(falls).toHaveLength(5);
    for (const { frames, fall } of falls) {
      const { width } = sizeOf(frames[0]);
      const lips = fall.lip?.frames ?? [];

      expect(lips.map((name) => sizeOf(name).width)).toEqual(lips.map(() => width));
      expect(sizeOf(fall.foam.frames[0]).width, frames[0]).toBe(width + BESIDE);
    }

    expect(falls).toContain(ROOTFALL);
  });

  it("runs the curtain's sheet only while its brim pours", () => {
    const [body, brim] = CURTAIN_FALLS;
    const pouring = CURTAIN.frames.map((name) => /burst|pour/.test(name));

    expect(brim).toBe(CURTAIN);
    expect(body.period).toBe(brim.period);
    expect(body.frames.map((name) => name === 'conduit-curtain')).toEqual(pouring);
  });

  it("plays the drum's water in step with the well's", () => {
    const { layers } = NP_WELL.shaft;
    const [tide, column] = ['tide', 'column'].map((name) =>
      layers.find((layer) => layer.name === `ride/np-${name}-0`),
    );

    expect(column.period).toBe(tide.period);
    expect(column.frames).toHaveLength(tide.frames.length);
  });
});
