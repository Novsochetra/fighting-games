// The day's scenes are each a few long pictures, laid so that a column is on the screen at
// `column - (camera - first) * parallax`; `lead` is how far before the zone's left wall the camera
// stands when the scene first shows, so a picture starts on the screen's left.
export const dayLayers =
  (scene, lead) =>
  (part, parallax, extra = {}) => ({
    name: `${scene}-${part}`,
    parallax,
    anchor: 'zone',
    shiftX: -lead * parallax,
    once: true,
    fade: true,
    ...extra,
  });

// what lies on the water slides a pixel to and fro under row `top`
export const shimmer = (top, period) => ({ ripple: { top, amount: 1, period } });

// the sky and the hill go on from the river's scene into the bridge's without a step: both count
// from the road's own start, at a speed that brings the two plates onto the same columns
const TURN = 60;
export const SKY_PARALLAX = TURN / 1986;
const SKY_SHIFT = 12;

export const RIVER_PLATE = { name: 'river-plate', parallax: SKY_PARALLAX, shiftX: SKY_SHIFT };
export const BRIDGE_PLATE = { ...RIVER_PLATE, shiftX: SKY_SHIFT - TURN };

export const hillAt = (step, zoneLeft, extra) => ({
  name: `hill-${step}`,
  parallax: SKY_PARALLAX,
  anchor: 'zone',
  shiftX: -zoneLeft * SKY_PARALLAX,
  once: true,
  ...extra,
});

// the light on the open river lies under all that stands in it
export const glintsFrom = (lead) => ({
  ...dayLayers('river', lead)('glints', 0.16, { ripple: { top: 112, amount: 2, period: 90 } }),
  order: 0.02,
});
