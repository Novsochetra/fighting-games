// the lamps on the shelf of the old gate, two and two, with the light of the tunnel's one
const twoLamps = (x, beat) => ({ name: 'halo-oil', x, y: 127, alpha: 0.2, flicker: 0.16, beat });

export const LEFT_FLAMES = [
  // the landing's sluice
  { name: 'halo-oil', x: -97, y: 184, alpha: 0.5, flicker: 0.16, beat: 2 },
  [twoLamps(84, 3), twoLamps(100, 4)],
];
