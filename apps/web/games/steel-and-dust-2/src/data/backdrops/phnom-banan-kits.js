// each kit eases into its own shade (`shade`, named in the theme's `kitShades`) from a block and a
// half under its walk line, never past `depthMax`, so deep ground still reads as its own stone; its
// back walls are laid over with a paler tone of it (`backTone`, as much as `backShade`), so raiders
// stand out against them
const stripKit = (name, shade, { depthMax, backShade, hollow }) => ({
  name: `pb-${name}`,
  autotile: true,
  strip: true,
  fringe: true,
  mat: true,
  depthShade: 1,
  depthMax,
  shade,
  backTone: `${shade}Back`,
  backShade,
  hollow,
});

// how deep the painted sides go in (SUNK in pb_painted_kit.py, and a pixel of a stone's own round edge)
const HOLLOW = 4;

export const PHNOM_BANAN_KITS = [
  stripKit('bank', 'pbBank', { depthMax: 0.3, backShade: 0.42, hollow: HOLLOW }),
  // the Riverbank's village path of worn river stones
  {
    ...stripKit('shore', 'pbBank', { depthMax: 0.3, backShade: 0.42, hollow: HOLLOW }),
    corners: true,
  },
  // its beam runs on before the posts, half of their block from each side
  stripKit('bridge', 'pbBridge', { depthMax: 0.3, backShade: 0.42, hollow: 8 }),
  {
    ...stripKit('stair', 'pbStair', { depthMax: 0.3, backShade: 0.42, hollow: HOLLOW }),
    corners: true,
  },
  {
    ...stripKit('shrine', 'pbShrine', { depthMax: 0.32, backShade: 0.4, hollow: HOLLOW }),
    corners: true,
  },
  {
    ...stripKit('deep', 'pbDeep', { depthMax: 0.46, backShade: 0.4, hollow: HOLLOW }),
    corners: true,
  },
  // its floor is one painting (tw-paving), whose round slabs leave gaps the kit's own top would fill
  {
    ...stripKit('summit', 'pbSummit', { depthMax: 0.34, backShade: 0.4 }),
    fringe: false,
    tops: false,
  },
];

// the walls painted for the back of hollows and halls, named by a zone's `backs`
export const PHNOM_BANAN_BACK_TEXTURES = [
  'pb-bank-back',
  'pb-shore-cave',
  'pb-shore-den',
  'pb-shore-culvert',
  'pb-stair-back',
  'st-cellar-back',
  'st-drain-back',
  'pb-shrine-back',
  'pb-deep-back',
];
