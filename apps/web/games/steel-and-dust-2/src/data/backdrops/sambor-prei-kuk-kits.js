// each zone's ground runs on in world pixels from its own wall (`fill-`), topped and edged from its
// long runs (`top-`) and hung with its own broken stones (`fringe-`); it eases into the zone's
// blue-teal shade under its walk line, and its back walls stand in a paler tone of that shade
const stripKit = (zone, looks) => ({
  name: `sp-${zone}`,
  autotile: true,
  strip: true,
  fringe: true,
  tops: true,
  crests: true,
  openTreads: true,
  depthShade: 1,
  shade: zone,
  backTone: `${zone}Back`,
  ...looks,
});

export const SAMBOR_PREI_KUK_KITS = [
  stripKit('forest', { depthMax: 0.32, backShade: 0.52 }),
  stripKit('moat', { depthMax: 0.32, backShade: 0.52 }),
  stripKit('ravine', { depthMax: 0.28, backShade: 0.5 }),
  stripKit('ravine-bed', {
    ...{ shade: 'ravineBed', backTone: 'ravineBack' },
    ...{ depthMax: 0.28, backShade: 0.5 },
  }),
  stripKit('fig', { depthMax: 0.28, backShade: 0.52 }),
  stripKit('dig', { depthMax: 0.28, backShade: 0.5 }),
  stripKit('terrace', { depthMax: 0.28, backShade: 0.5 }),
];
