// how deep the painted sides go in, a stone's own round edge
const HOLLOW = 4;

// each kit eases into its own shade (`shade`, named in the theme's `kitShades`) under its walk line,
// never past `depthMax`; its back walls are laid over with a paler tone of it, so raiders stand out
const stripKit = (name, shade, { depthMax, backShade }) => ({
  name: `sd-${name}`,
  autotile: true,
  strip: true,
  fringe: true,
  mat: true,
  corners: true,
  floorsRunOn: true,
  depthShade: 1,
  depthMax,
  shade,
  backTone: `${shade}Back`,
  backShade,
  hollow: HOLLOW,
});

export const BANTEAY_SREI_DAWN_KITS = [
  stripKit('road', 'sdRoad', { depthMax: 0.3, backShade: 0.42 }),
  stripKit('way', 'sdRoad', { depthMax: 0.3, backShade: 0.42 }),
  stripKit('bank', 'sdBank', { depthMax: 0.3, backShade: 0.42 }),
  stripKit('court', 'sdCourt', { depthMax: 0.3, backShade: 0.42 }),
  stripKit('hall', 'sdHall', { depthMax: 0.3, backShade: 0.42 }),
  stripKit('plat', 'sdPlat', { depthMax: 0.3, backShade: 0.42 }),
];
