const WALK_ROW = 184;

// what is set into a face by the screen's row of its top, on ground of one rise: a piece is laid by
// how far its foot is under that ground's top
const onRise = (rise) => (x, name, tall, top) => [x, name, WALK_ROW - rise - top - tall];

// over a gap it is laid from the gap's bed
const overWater = onRise(-160);
const onLanding = onRise(16);
const onStep = onRise(48);
const onPier = onRise(64);
const onPaving = onRise(32);
const onTread = onRise(40);
const onPlinth = onRise(48);

// the causeway's face from its edge down: the kerb over its step, its pier and along its paving to
// the screen's end, then what hangs over it
const KERB = [
  onStep(100, 'court-kerb-step', 14, 136),
  onPier(124, 'court-kerb-head', 14, 120),
  onPaving(262, 'court-kerb-paving', 19, 152),
  // what the low sun throws along it to the right: the pier's shade and each pedestal's
  onPaving(175, 'court-shade-head', 6, 152),
  onPaving(222, 'court-shade-pedestal', 6, 152),
  onTread(283, 'court-shade-pedestal', 6, 152),
];

const HEAD = [
  onStep(98, 'court-quoins', 56, 149),
  onPier(114, 'court-quoins-high', 18, 134),
  // the paving's slab, going on across the pier
  onPier(124, 'court-band', 6, 152),
  onPier(116, 'court-spout', 10, 169),
  onPier(116, 'court-kerb-stain', 26, 174),
  onPier(132, 'court-vine-a', 32, 121),
];

// the dusk the wall runs into under the tower, and the kerb's own shade along the top of it
const WALL = [
  onPaving(204, 'court-shade-paving', 4, 165),
  onPlinth(326, 'court-dusk', 36, 164),
  onPlinth(326, 'court-shade-tower', 4, 165),
];

const ARCHES = [
  onPaving(169, 'court-arch-whole', 38, 166),
  onPaving(239, 'court-arch-worn', 38, 166),
  onPlinth(366, 'court-bay', 54, 152),
  onPaving(204, 'court-niche', 22, 169),
  onPaving(150, 'court-vine-c', 13, 152),
  onPaving(262, 'court-vine-b', 21, 153),
  // the root that pushed the kerb's panel out, which lies in the water at the first arch's foot
  onPaving(190, 'court-kerb-root', 32, 154),
];

const PLINTH = [
  onPlinth(332, 'court-niche-worn', 28, 163),
  onPlinth(289, 'court-water-steps', 42, 163),
];

export const COURT_DRESS = [
  onLanding(76, 'court-landing', 58, 144),
  // the planks that run in off the screen to where the stage swings
  overWater(-3, 'court-outrigger', 50, 152),
  // the raiders' shear legs, the stage hanging from them, the lookout lashed across them
  onLanding(62, 'court-shears', 152, 48),
  [242, 'court-heron', 'top'],
  ...KERB,
  ...HEAD,
  ...WALL,
  ...ARCHES,
  ...PLINTH,
  [218, 'court-tuft'],
];
