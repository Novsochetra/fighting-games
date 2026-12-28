// each kit eases into its own slate-teal shade (`shade`, named in the theme's `kitShades`) under its
// walk line, never past `depthMax`; its back walls are laid over with a paler tone of it (`backTone`,
// as much as `backShade`), so dark raiders stand out against them
const stripKit = (name, shade, { depthMax, backShade }) => ({
  name: `bc-${name}`,
  autotile: true,
  strip: true,
  fringe: true,
  mat: true,
  depthShade: 1,
  depthMax,
  shade,
  backTone: `${shade}Back`,
  backShade,
});

// kits with pictures of their hanging strip's open ends, so it runs along an arch in one curve
// (strip-flow.js), and with their back walls shaded right up to a pier (strip-snug.js)
const archedKit = (...given) => ({ ...stripKit(...given), ends: true, snug: true });

export const BANTEAY_CHHMAR_KITS = [
  archedKit('baray', 'bcBaray', { depthMax: 0.36, backShade: 0.45 }),
  // the baray's cracked lake bed: a second top, by a zone's `materials`
  archedKit('bed', 'bcBed', { depthMax: 0.34, backShade: 0.45 }),
  archedKit('cause', 'bcCause', { depthMax: 0.36, backShade: 0.45 }),
  archedKit('sanct', 'bcSanct', { depthMax: 0.26, backShade: 0.4 }),
  archedKit('gallery', 'bcGallery', { depthMax: 0.32, backShade: 0.42 }),
  archedKit('yard', 'bcYard', { depthMax: 0.32, backShade: 0.42 }),
  archedKit('heart', 'bcHeart', { depthMax: 0.34, backShade: 0.4 }),
];

// the walls painted for the back of hollows and halls, named by a zone's `backs`
export const BANTEAY_CHHMAR_BACK_TEXTURES = ['bc-baray-back', 'bc-yard-back', 'bc-heart-back'];
