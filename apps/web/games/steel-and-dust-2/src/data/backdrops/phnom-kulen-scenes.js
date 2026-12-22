// each Phnom Kulen zone's own scene, in assets/backdrops/phnom-kulen/: a near layer behind the
// fight and a front layer before it, each laid across its zone and only there
// (src/render/scene/zone-scenes.js). Each near layer drifts just fast enough that one whole copy
// fits its zone, and its ends thin out, so an end that shows on screen stops on no straight line;
// the trail's and the pool's ends stay off their zones' lock screens. A negative offsetY draws a
// layer higher, over top rows that repeat its paint, so a screen shake never shows sky over it.
// Dawn has no lamps to light, so no layer has `lights`
export const PHNOM_KULEN_SCENES = {
  trail: {
    layers: [{ name: 'trail-near', parallax: 0.66, offsetY: -8 }],
    fronts: [{ name: 'trail-front', parallax: 1.2, offsetY: 12 }],
  },
  river: {
    layers: [{ name: 'river-near', parallax: 0.44 }],
    fronts: [{ name: 'river-front', parallax: 1.2, offsetY: 12 }],
  },
  climb: {
    layers: [
      {
        name: 'climb-near',
        parallax: 0.45,
        // the great falls pour down the cliff, a frame every tenth of a second
        flow: { name: 'climb-falls', x: 282, y: 53, frames: 12, period: 6 },
      },
    ],
    fronts: [{ name: 'climb-front', parallax: 1.15, offsetY: 12 }],
  },
  summit: {
    layers: [{ name: 'summit-near', parallax: 0.74 }],
    fronts: [{ name: 'summit-front', parallax: 1.2, offsetY: 12 }],
  },
  pool: {
    layers: [{ name: 'pool-near', parallax: 0.7, offsetY: -8 }],
    fronts: [{ name: 'pool-front', parallax: 1.15, offsetY: 12 }],
  },
};
