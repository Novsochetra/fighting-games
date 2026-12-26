// walked into from the causeway, whose lake ends behind the giant's trunk: the wood begins there, whole, and
// fades only after the hoist has gone down. All of it but the far forest stays behind then
const far = (name, parallax, shiftX) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  fade: 'ends',
  once: true,
  ride: false,
});

// what stands on the road's own plane, its columns the zone's offsets from `shiftX`
const standing = (name, shiftX = 0) => ({
  name,
  parallax: 1,
  anchor: 'zone',
  shiftX,
  once: true,
  ride: false,
});

// `NEAR` columns stand before the zone's own, for what is passed on the way in, over the lake still
const NEAR = -420;
const near = (name, parallax, shiftX = NEAR) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  once: true,
  ride: false,
  uncut: true,
});

export const POOLS_SCENE = {
  plate: { name: 'pool-sky', parallax: 0.03, shiftX: -12 },
  grade: { multiply: ['garden', 0.08], sun: ['paleGold', 0.07, 'left'] },
  layers: [
    far('pool-mid', 0.35, -110),
    far('pool-under', 0.6, -180),
    far('pool-bank', 0.7, -210),
    // green and shut by the giant, gold round the sanctuary, dusty at the camp
    standing('pool-air', -240),
    // the giants, the chapels, and the round sanctuary and the horse across the central pool
    { ...standing('pool-stand', -240), uncut: true },
  ],
  // the roof comes in over the open lake by its bare twigs, before anything else that is near
  fronts: [near('pool-canopy', 1.15, NEAR - 96), near('pool-front', 1.25)],
  ambient: [],
};
