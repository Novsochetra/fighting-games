// the camera's offset into the zone as its scene first shows: the road starts 300 before it
const LEAD = 300;
// the great fig on the bank, in the middle of the road between the zones: the dry lake ends behind it
// and the full one begins
const SHORE = 1302;
const SHORE_WIDTH = 330;

// a picture whose column 0 is at the screen's left as the road starts
const plain = (name, parallax) => ({
  name: `baray-${name}`,
  parallax,
  anchor: 'zone',
  shiftX: -LEAD * parallax,
  once: true,
});

export const BARAY_SCENE = {
  plate: { name: 'baray-plate', parallax: 0.03, shiftX: -6 },
  cutAt: SHORE,
  cutBlend: 40,
  layers: [
    // the far shore trembles in the heat over the plain
    { ...plain('zone-far', 0.16), ripple: { top: 88, amount: 1, period: 96 } },
    plain('zone-palms', 0.28),
    plain('zone-mid', 0.42),
    plain('zone-near', 0.66),
    {
      name: 'lake-shore',
      parallax: 1,
      anchor: 'zone',
      shiftX: SHORE - SHORE_WIDTH / 2,
      once: true,
      uncut: true,
      order: 2,
    },
  ],
  fronts: [plain('front', 1.25)],
  ambient: [],
};
