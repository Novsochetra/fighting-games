// laid by the strip drawer; the shades are names of the theme's own (`ground.kitShades`)
const stripKit = (zone, shade, looks) => ({
  name: `pk-${zone}`,
  autotile: true,
  strip: true,
  fringe: true,
  mat: true,
  tuckedShade: true,
  depthShade: 1,
  shade,
  backTone: `${shade}Back`,
  ...looks,
});

export const PREAH_KHAN_KITS = [
  stripKit('road', 'pkRoad', { depthMax: 0.3, backShade: 0.52 }),
  // the first zone's own: its ground is one painting (`road/painted-*`), and this is only what lies under it
  stripKit('laterite', 'pkRoad', { mat: false, tops: false, depthMax: 0.3, backShade: 0.52 }),
  stripKit('bed', 'pkBed', { depthMax: 0.2, backShade: 0.5 }),
  // the carved band is the wall's own top's; the yard, the stairs and the floors within have none. Its
  // stones are painted with their own shade (`pk_wall_painted_kit.py`)
  stripKit('wall', 'pkWall', { depthMax: 0, backShade: 0.52, low: 60 }),
  stripKit('gallery', 'pkGallery', { depthMax: 0.46, depthParts: 4, backShade: 0.55 }),
  stripKit('court', 'pkCourt', { depthMax: 0.3, backShade: 0.52 }),
];
