import { describe, expect, it } from 'vitest';
import { zoneOnRide } from '../../../../src/render/ride/zone-kit.js';

const kitOf = (extra = {}) => ({ ready: true, image: 'older', shading: {}, ...extra });
const createCanvas = () => ({});

function onRide(kit) {
  const scene = {
    theme: 'kohKer',
    mission: { zones: [{ tiles: { kit: 'stone' } }] },
    backdrop: { tiles: { kits: { stone: kit }, createCanvas } },
  };

  return zoneOnRide(scene, 0, { cameraX: 40, offsetY: 12 });
}

describe('a zone’s kit on a ride', () => {
  it('is its cells, where the ride draws it', () => {
    expect(onRide(kitOf())).toEqual({
      cameraX: 40,
      offsetY: 12,
      kit: 'older',
      wall: null,
      strip: null,
    });
    expect(onRide(kitOf({ ready: false })).kit).toBeNull();
  });

  it('is its wall for a kit with a block tile, in the kit’s own shade', () => {
    const block = { ready: true, image: 'block' };
    const { wall, strip } = onRide(kitOf({ block, shading: { shade: 'laterite' } }));

    expect(wall).toMatchObject({ block: 'block', cap: null, shading: { shade: 'laterite' } });
    expect(strip).toBeNull();
  });

  it('is its strips for a strip kit, laid with the road’s own shades', () => {
    const kit = kitOf({ shading: { strip: true } });
    const { strip } = onRide(kit);

    expect(strip.kit).toBe(kit);
    expect(strip.createCanvas).toBe(createCanvas);
    expect(strip.shade.kits.laterite).toBeDefined();
  });
});
