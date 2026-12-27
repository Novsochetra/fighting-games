// where the moat's left wall stands by the galleries' offsets
const MOAT_FROM_GALLERY = 1260;

// the three oil cups on the block before the last tower's door, by the moat's offsets. They stand on the galleries' half of the
// road, where the two airs cross, so both zones lay them. What the water shows of them is the galleries' (`gleam-cups`)
export const TOWER_FROM_MOAT = [{ name: 'halo-oil', x: -225, y: 134, alpha: 0.9, flicker: 0.3 }];
export const TOWER_FROM_GALLERY = TOWER_FROM_MOAT.map((light) => ({
  ...light,
  x: light.x + MOAT_FROM_GALLERY,
}));

// one small lamp on each step from the gate down to the quay, with a quarter of the light of a row of them: over the open water
// a stronger one is a round disc. The galleries' lights have what the water shows of them (`gleam-step-a`, `-b`)
export const STEP_LAMPS = [
  { name: 'halo-oil', x: -36, y: 141, alpha: 0.22, flicker: 0.3 },
  { name: 'halo-oil', x: -20, y: 149, alpha: 0.22, flicker: 0.3 },
];
