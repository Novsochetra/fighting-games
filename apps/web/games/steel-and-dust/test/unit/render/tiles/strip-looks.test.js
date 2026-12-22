import { describe, expect, it } from 'vitest';
import { stripLooks } from '../../../../src/render/tiles/strip-looks.js';

const loaded = (width, height) => ({ ready: true, image: { width, height } });
const kit = (extra = {}) => ({
  atlas: 'atlas',
  fill: loaded(128, 96),
  fringe: loaded(256, 24),
  shading: { shade: 'clay', depthMax: 0.3 },
  ...extra,
});
const shade = { color: 'grey', kits: { clay: 'brown' } };

describe('the looks a strip zone wears', () => {
  it('are its kits’ pictures and their own shade, numbered from 1', () => {
    const [none, look] = stripLooks([kit()], shade);

    expect(none).toBeNull();
    expect(look.fill).toMatchObject({ width: 128, height: 96 });
    expect(look.fringe).toMatchObject({ width: 256, height: 24 });
    expect(look.shading).toMatchObject({ color: 'brown', depthMax: 0.3 });
  });

  it('lay a back wall in a tone of its own, or in the kit’s shade', () => {
    const toned = kit({ shading: { shade: 'clay', backTone: 'clayBack' } });
    const shades = { ...shade, kits: { ...shade.kits, clayBack: 'pale' } };

    expect(stripLooks([toned], shades)[1].shading.backColor).toBe('pale');
    expect(stripLooks([toned], shade)[1].shading.backColor).toBe('brown');
  });

  it('lay the atlas’s own fill cells for a fill that failed, and hang nothing for a fringe', () => {
    const [, look] = stripLooks([kit({ fill: { ready: false }, fringe: null })], shade);

    expect(look.fill).toEqual({ image: 'atlas', sy: 48, width: 128, height: 16 });
    expect(look.fringe).toBeNull();
  });

  it('lay their tops from a long picture only where the kit has one', () => {
    const [, plain, long] = stripLooks([kit(), kit({ tops: loaded(1152, 32) })], shade);

    expect(plain.tops).toBeNull();
    expect(long.tops).toMatchObject({ width: 1152, height: 32 });
  });

  it('are one and the same for a kit worn twice, so it joins itself without a seam', () => {
    const clay = kit();
    const looks = stripLooks([clay, kit(), clay], shade);

    expect(looks[3]).toBe(looks[1]);
    expect(looks[2]).not.toBe(looks[1]);
  });
});
