// each kit eases into its own stone's darkest tone (`shade`, named in the theme's `kitShades`) from
// a block and a half under its walk line, and never past `depthMax`, so deep ground still reads as
// its own material; its back walls are laid over with a paler tone of it (`backTone`, as much as
// `backShade`), so dark raiders stand out against them
const stripKit = (name, shade, { depthMax, backShade, tops = false }) => ({
  name: `pd-${name}`,
  autotile: true,
  strip: true,
  fringe: true,
  tops,
  depthShade: 1,
  depthMax,
  shade,
  backTone: `${shade}Back`,
  backShade,
});

export const PHNOM_DA_KITS = [
  stripKit('fields', 'pdFields', { depthMax: 0.34, backShade: 0.5, tops: true }),
  // the old brick sluice in the fields, let into their dike by a zone's `materials`
  stripKit('sluice', 'pdSluice', { depthMax: 0.3, backShade: 0.3, tops: true }),
  stripKit('village', 'pdVillage', { depthMax: 0.3, backShade: 0.45 }),
  stripKit('cut', 'pdCut', { depthMax: 0.34, backShade: 0.42 }),
  stripKit('cave', 'pdCave', { depthMax: 0.56, backShade: 0.4 }),
  // the cave's dry rock, where no water runs over it: its own boulders under a bare worn top
  stripKit('cave-rock', 'pdCaveRock', { depthMax: 0.56, backShade: 0.4 }),
  // and its wet rock, under the mud the last flood left on it
  stripKit('cave-silt', 'pdCaveRock', { depthMax: 0.56, backShade: 0.4 }),
  stripKit('terrace', 'pdTerrace', { depthMax: 0.32, backShade: 0.42 }),
  stripKit('court', 'pdCourt', { depthMax: 0.3, backShade: 0.42 }),
];
