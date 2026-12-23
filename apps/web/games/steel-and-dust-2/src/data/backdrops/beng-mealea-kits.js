// each kit eases into its own stone's darkest tone (`shade`, named in the theme's `kitShades`) from a
// block and a half under its walk line, and never past `depthMax`, so deep ground still reads as what
// it is; its back walls are laid over with a paler tone of it (`backTone`, as much as `backShade`)
const stripKit = (name, shade, { depthMax, backShade }) => ({
  name: `bm-${name}`,
  autotile: true,
  strip: true,
  fringe: true,
  tops: false,
  depthShade: 1,
  depthMax,
  shade,
  backTone: `${shade}Back`,
  backShade,
});

export const BENG_MEALEA_KITS = [
  stripKit('bank', 'bmBank', { depthMax: 0.32, backShade: 0.42 }),
  stripKit('cause', 'bmCause', { depthMax: 0.34, backShade: 0.42 }),
  stripKit('deck', 'bmDeck', { depthMax: 0.3, backShade: 0.42 }),
  stripKit('rubble', 'bmRubble', { depthMax: 0.36, backShade: 0.42 }),
  stripKit('roof', 'bmRoof', { depthMax: 0.34, backShade: 0.42 }),
  stripKit('pass', 'bmPass', { depthMax: 0.4, backShade: 0.42 }),
  stripKit('heap', 'bmHeap', { depthMax: 0.4, backShade: 0.42 }),
];
