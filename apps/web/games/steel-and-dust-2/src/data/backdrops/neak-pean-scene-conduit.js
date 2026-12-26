// under the temple there is no sky, only jade light and a hall of pillars behind the drain's wall;
// what stands on the road's own plane is dressing, so it goes with the ground on the rides
const deep = (name, parallax) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX: 0,
  once: true,
  // unfaded it would stand over the pools' last screen, a zone before its own
  fade: true,
  ride: false,
});

export const CONDUIT_SCENE = {
  plate: { name: 'conduit-light', parallax: 0.03 },
  grade: { multiply: ['aqua', 0.12], sun: ['aquaRim', 0.05, 'left'] },
  layers: [deep('conduit-hall', 0.25), deep('conduit-drain', 0.6)],
  fronts: [deep('conduit-fore', 1.2)],
  ambient: [],
};
