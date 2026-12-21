// each Ta Prohm zone's own scene, in assets/backdrops/ta-prohm/: its far plate, the layers behind
// the fight and in front of it, and its own air (src/render/scene/zone-scenes.js, scene-air.js).
// Late afternoon, the sun low in the west: light from the upper left, shafts slanting down right
export const TA_PROHM_SCENES = {
  yard: {
    plate: { name: 'yard-plate', parallax: 0.04 },
    layers: [
      { name: 'yard-mid', parallax: 0.3 },
      { name: 'yard-trunks', parallax: 0.55, offsetY: -14 },
    ],
    fronts: [
      { name: 'yard-canopy', parallax: 1.15, offsetY: -75, bob: 1 },
      { name: 'yard-front', parallax: 1.2, offsetY: 172 },
    ],
    ambient: [
      {
        kind: 'shafts',
        plane: 'back',
        slope: 0.45,
        drift: 0.3,
        fade: [0.22, 0.1],
        shafts: [
          { x: 96, width: 14 },
          { x: 124, width: 7 },
          { x: 300, width: 18 },
        ],
      },
      // the still shaft that lands on the floor about to break, so the last of the Yard is lit
      {
        kind: 'shafts',
        // it lands on the floor, so it falls over the paving and whoever stands in it
        plane: 'front',
        world: true,
        slope: 0.45,
        fade: [0.28, 0.2],
        motes: 8,
        shafts: [{ x: 614, width: 26, floor: 168 }],
      },
      { kind: 'birds', plane: 'back', period: 500, y: 46 },
      // the Yard's paving is at rise 16, so the mist lies along the gallery's foot above it
      { kind: 'mist', plane: 'back', y: 146, height: 22, drift: 0.35, strength: 1.8 },
      { kind: 'motes', plane: 'back', count: 24, drift: 0.5, top: 40, bottom: 176 },
      { kind: 'butterflies', plane: 'back', count: 5, top: 110, bottom: 170, drift: 0.45 },
      { kind: 'leaves', plane: 'front', count: 14, drift: 1.1, wind: 0.12, fleck: true },
    ],
  },
  tunnels: {
    plate: { name: 'tunnel-plate', parallax: 0.04 },
    layers: [],
    fronts: [],
    ambient: [
      // the back walls stand in front of the far air down here, so the tunnels' air is in front
      { kind: 'motes', plane: 'front', count: 16, drift: 0.9, top: 60, bottom: 180 },
      { kind: 'fireflies', plane: 'front', count: 14, drift: 1.0, top: 90, bottom: 190 },
      { kind: 'mist', plane: 'back', y: 160, height: 16, drift: 0.25, strength: 1.5 },
      // water drips from the roots through the ceiling and splashes on the floor
      {
        kind: 'trickle',
        plane: 'front',
        drift: 1,
        drops: true,
        emitters: [
          { x: 70, y: 48, fall: 136 },
          { x: 180, y: 40, fall: 144 },
          { x: 470, y: 40, fall: 80 },
          { x: 600, y: 120, fall: 48 },
          { x: 990, y: 96, fall: 72 },
        ],
      },
    ],
  },
  roof: {
    plate: { name: 'roof-plate', parallax: 0.04 },
    layers: [
      { name: 'roof-far', parallax: 0.15, offsetY: -20 },
      { name: 'roof-mid', parallax: 0.35, offsetY: -40 },
      { name: 'roof-near', parallax: 0.7, offsetY: -50 },
    ],
    fronts: [
      // low enough to hide the tops of the tree's legs astride the ridge
      { name: 'roof-canopy', parallax: 1.15, offsetY: -40, bob: 1 },
      // it stops at the last roof, so the trunk is walked with nothing in front of it
      { name: 'roof-front', parallax: 1.2, offsetY: 178, inZone: true },
    ],
    ambient: [
      {
        kind: 'shafts',
        plane: 'back',
        slope: 0.45,
        drift: 0.3,
        fade: [0.22, 0.1],
        shafts: [
          { x: 60, width: 20 },
          { x: 150, width: 9 },
          { x: 290, width: 24 },
        ],
      },
      // the long shaft on the fallen trunk's root plate
      {
        kind: 'shafts',
        plane: 'front',
        world: true,
        slope: 0.45,
        fade: [0.28, 0.2],
        motes: 8,
        shafts: [{ x: 1409, width: 30, floor: 136 }],
      },
      { kind: 'birds', plane: 'back', period: 500, y: 40 },
      { kind: 'motes', plane: 'back', count: 20, drift: 0.5, top: 40, bottom: 140 },
      { kind: 'butterflies', plane: 'back', count: 4, top: 70, bottom: 130, drift: 0.45 },
      { kind: 'leaves', plane: 'front', count: 16, drift: 1.1, wind: 0.22, fleck: true },
    ],
  },
  tree: {
    plate: { name: 'vista-plate', parallax: 0.04 },
    // once the Guardian sleeps the court fills with fireflies
    afterBoss: [{ kind: 'fireflies', plane: 'front', count: 10, drift: 1.0, top: 90, bottom: 190 }],
    // the court is one fixed picture, laid on the zone
    layers: [{ name: 'tree-court', parallax: 1, anchor: 'zone' }],
    fronts: [{ name: 'yard-canopy', parallax: 1.15, offsetY: -60, bob: 1 }],
    ambient: [
      { kind: 'motes', plane: 'back', count: 14, drift: 0.9, top: 50, bottom: 180 },
      { kind: 'butterflies', plane: 'back', count: 3, top: 100, bottom: 170, drift: 0.9 },
      { kind: 'fireflies', plane: 'front', count: 10, drift: 1.0, top: 110, bottom: 190 },
      // silk-cotton fluff drifting down through the court
      { kind: 'leaves', plane: 'front', count: 10, drift: 1.0, wind: 0.05, color: 'fluff' },
      { kind: 'mist', plane: 'back', y: 160, height: 18, drift: 0.3, strength: 1.6 },
      { kind: 'leaves', plane: 'front', count: 6, drift: 1.1, wind: 0.1 },
      // a shaft onto the face in the wall, and a broad one where the Guardian rises
      {
        kind: 'shafts',
        plane: 'front',
        world: true,
        slope: 0.45,
        fade: [0.22, 0.1],
        shafts: [
          { x: 51, width: 28 },
          { x: 117, width: 60 },
        ],
      },
    ],
  },
};
