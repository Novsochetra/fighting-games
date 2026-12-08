// the midday sun on the Lower Tiers, laid as dressing (a raise is how far a piece's foot is over
// the walk line at its spot): short teal shadows falling down to the right from each deck's planks,
// the hung block, the covers, the fig and the derrick's boom (`shade-<width>`, from their top-left
// corners), a contact shadow on the walk line under each thing standing there, and the zone's dust
// puffing off the torn facing and the decks every two seconds; the tunnel's and the pit's shade and
// the lanterns' light over it are the zone's `lights`
const SHADE_ROWS = 12;
const SHADE = { kind: 'wash', color: 'deepShade', blend: 'multiply' };

// a shadow's top on the underside of what casts it, `under` over the ground
const shade = (left, width, under) => [left, `shade-${width}`, under - SHADE_ROWS];

const contact = (x, width) => [x, `contact-${width}`, -2];

export const TIERS_CONTACTS = [
  ...[140, 196, 280, 330, 376, 470, 500, 580, 700, 760, 790, 812].map((x) => contact(x, 16)),
  ...[606, 906, 984, 1040].map((x) => contact(x, 24)),
  contact(250, 32),
  ...[474, 936, 1030].map((x) => contact(x, 48)),
  // the chests, the scaffold tower, the block stack, the tarp shelter and the derrick's feet
  ...[130, 620, 920].map((x) => contact(x, 24)),
  ...[300, 960, 1020, 1060].map((x) => contact(x, 48)),
];

export const TIERS_SHADES = [
  shade(296, 48, 28),
  shade(368, 48, 28),
  shade(416, 32, 44),
  shade(904, 48, 28),
  shade(956, 32, 44),
  shade(992, 48, 28),
  // the hung block over the pit, the covers' right feet, the fig and the derrick's boom
  shade(664, 32, 36),
  ...[262, 496, 958, 1047].map((left) => shade(left, 32, 0)),
  shade(752, 64, 0),
  shade(980, 96, 0),
  // the chests, the scaffold tower, the block stack, the tarp shelter and the drums on the paving
  ...[142, 632, 932, 990].map((left) => shade(left, 16, 0)),
  ...[312, 972, 1032].map((left) => shade(left, 32, 0)),
  shade(1084, 64, 0),
];

export const TIERS_DUST = [
  [400, 'dust', 44],
  [392, 'dust', 34],
  [928, 'dust', 34],
];

// the tunnel's shade deepening from its mouth to the back, and the lantern's pool at the mouth
export const TIERS_LIGHTS = [
  {
    kind: 'wash',
    color: 'deepShade',
    from: 440,
    to: 520,
    topRise: 44,
    bottomRise: 0,
    alpha: 0.12,
    alphaTo: 0.45,
    blend: 'multiply',
  },
  // the tunnel's shade carried over the stair's first tread, thinning out over the second
  { ...SHADE, from: 504, to: 530, topRise: 44, bottomRise: 0, alpha: 0.55 },
  { ...SHADE, from: 530, to: 548, topRise: 44, bottomRise: 0, alpha: 0.55, alphaTo: 0.05 },
  { kind: 'wash', color: 'amber', from: 422, to: 452, topRise: 36, bottomRise: 0, alpha: 0.2 },
  // the pit's shade and its lantern's pool
  { ...SHADE, from: 640, to: 704, topRise: 64, bottomRise: 32, alpha: 0.3, alphaTo: 0.42 },
  { kind: 'wash', color: 'amber', from: 670, to: 700, topRise: 56, bottomRise: 32, alpha: 0.2 },
  // the lanterns' own light over the shade: a pool on the tunnel floor and the stack's top, one in
  // the pit's niche, and a halo on each flame
  { kind: 'glow', piece: 'pool-amber', at: 424, rise: 2 },
  { kind: 'glow', piece: 'pool-amber', at: 474, rise: 41 },
  { kind: 'glow', piece: 'halo-amber', at: 424, rise: 10 },
  { kind: 'glow', piece: 'pool-amber', at: 684, rise: 34 },
  { kind: 'glow', piece: 'halo-amber', at: 684, rise: 42 },
];
