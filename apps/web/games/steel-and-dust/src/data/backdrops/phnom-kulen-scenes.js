// each Phnom Kulen zone's own scene, in assets/backdrops/phnom-kulen/: a near layer behind the
// fight and a front layer before it, each laid across its zone and only there
// (src/render/scene/zone-scenes.js). Each near layer drifts just fast enough to lay one whole copy
// across its zone, so no bare gap shows at its end; the trail's and the pool's drift at 0.6 or
// more, so their ends stay out of their zones' first and last screens. A negative offsetY draws a
// layer higher, so a screen shake never shows the sky over what hangs from its top. Dawn has no
// lamps to light, so no layer has `lights`
export const PHNOM_KULEN_SCENES = {
  trail: {
    layers: [{ name: 'trail-near', parallax: 0.6, offsetY: -8 }],
    fronts: [{ name: 'trail-front', parallax: 1.2, offsetY: 12 }],
  },
  river: {
    layers: [{ name: 'river-near', parallax: 0.44 }],
    fronts: [{ name: 'river-front', parallax: 1.2, offsetY: 12 }],
  },
  climb: {
    layers: [{ name: 'climb-near', parallax: 0.27 }],
    fronts: [{ name: 'climb-front', parallax: 1.15, offsetY: -8 }],
  },
  summit: {
    layers: [{ name: 'summit-near', parallax: 0.6 }],
    fronts: [{ name: 'summit-front', parallax: 1.2, offsetY: 12 }],
  },
  pool: {
    layers: [{ name: 'pool-near', parallax: 0.6 }],
    fronts: [{ name: 'pool-front', parallax: 1.15, offsetY: 12 }],
  },
};
