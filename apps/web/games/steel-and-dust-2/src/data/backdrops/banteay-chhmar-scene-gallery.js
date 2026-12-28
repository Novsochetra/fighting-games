import { beside, clouds, plane, standing } from './banteay-chhmar-temple-planes.js';

// The carved wall and what its openings under the plinth show, a pewter sky with a peach band behind it,
// the ruined court through its breaches, and the raiders' yard far below past its broken end. The wall's
// picture starts 320 before the zone: a column of it is the offset + 320. Its four planes are made by
// concepts/stages/banteay-chhmar/scripts/bc_zone_gallery.py
export const GALLERY_SCENE = {
  plate: { name: 'gallery-sky', parallax: 0.03, shiftX: -16 },
  layers: [
    clouds('gallery-clouds', 0.03),
    plane('gallery-far', 0.12, -64),
    beside('gallery-mid', 0.35, -187, {
      stir: [
        [0, 4, 72, 44],
        [326, 14, 48, 36],
        [586, 8, 110, 60],
      ],
    }),
    beside('gallery-yard', 0.65, -347),
    standing('gallery-carved', -320),
  ],
  fronts: [beside('gallery-front', 1.2, -350, { fade: false })],
  ambient: [],
};
