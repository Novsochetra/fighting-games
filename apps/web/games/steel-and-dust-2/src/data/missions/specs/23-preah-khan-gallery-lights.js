// the light of the evening, of the split and of the lamps on the water, and what stands over it upside down. The pools are drawn
// over a zone's dressing, and a `glow` over the pools: `pk_hall_painted_light.py` and `_shown.py` print the rise that puts each
// on the water. No shade is laid on the stones: what is painted is what is seen
const ON_WATER = [
  { piece: 'gleam-drain', at: 75, rise: -24 },
  { piece: 'gleam-split', at: 528, rise: -22 },
  { piece: 'gleam-oil', at: 623, rise: -24 },
  { piece: 'gleam-west', at: 406, rise: -23 },
  { piece: 'gleam-east', at: 604.5, rise: -23 },
  // the near end of the sun's path under the great arch, for as long as its far end is seen in the arch: a shorter while than the
  // sun is in the door, as the path lies on the far water, which goes by slower than the arch
  { piece: 'gleam-arch', at: 757, rise: -22, seen: [556, 580, 620, 640] },
  // PixelLab's: `pk_pixellab_light.py`
  { piece: 'gleam-cups', at: 1033, rise: -22 },
  // the two small lamps on the steps, from `pk_hall_painted_steps.py`
  { piece: 'gleam-step-a', at: 1224, rise: -20 },
  { piece: 'gleam-step-b', at: 1240, rise: -19 },
];

export const GALLERY_LIGHTS = ON_WATER.map((lying) => ({ kind: 'glow', ...lying }));
