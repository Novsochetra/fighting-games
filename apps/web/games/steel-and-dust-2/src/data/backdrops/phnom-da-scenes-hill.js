const zoneLayer = (name, parallax, shiftX, extra = {}) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  ...extra,
});

const still = (name, parallax, shiftX, extra = {}) =>
  zoneLayer(name, parallax, shiftX, { fade: true, once: true, ...extra });

const standing = (name, parallax, shiftX, extra = {}) =>
  still(name, parallax, shiftX, { ride: false, ...extra });

const front = (name, parallax, shiftX) => zoneLayer(name, parallax, shiftX, { once: true });

// the village's scene stops on a line of its own at the bridge, and a scene that starts on such a
// line runs on over every zone after it unless it has one too: mid-road, never on the screen, as
// a ride leaves each of these zones before it
const RIDE_CUT = 1302;

// how the storm bends the quarry's palms and bamboo, the higher the more
const GUSTY = { lean: -3.6, sway: 2, period: 150 };

export const PHNOM_DA_HILL_SCENES = {
  cut: {
    // the village's sky, carried on where the bridge crosses it
    plate: { name: 'sky-rain', parallax: 0.03, shiftX: -100 },
    grade: { multiply: ['slate', 0.22] },
    layers: [
      // the storm runs before the wind: its bellies slow and high, torn scud quicker under them
      { name: 'cut-cloud', parallax: 0.04, anchor: 'zone', drift: 0.12, order: 0.04, fade: true },
      { name: 'cut-scud', parallax: 0.05, anchor: 'zone', drift: 0.34, order: 0.05, fade: true },
      // darkest over the pit: a bank of it that comes on as he nears the smith
      still('cut-bank', 0.04, 0, { order: 0.055, fadeIn: [330, 700] }),
      { name: 'rain-curtain', parallax: 0.07, anchor: 'zone', drift: 0.3, order: 0.15, fade: true },
      // a gust's veil of heavier rain, blown across every six seconds
      {
        name: 'cut-gust',
        parallax: 0.6,
        anchor: 'zone',
        drift: 1.8,
        order: 0.55,
        fade: true,
        ride: false,
      },
      still('cut-far', 0.09, -48, { ripple: { top: 112, amount: 1, period: 90 } }),
      still('tower-mid', 0.2, 354),
      standing('cut-mid-still', 0.25, -134),
      standing('cut-mid-plants', 0.25, -134, { order: 0.251, plume: { ...GUSTY, foot: 122 } }),
      standing('cut-near-still', 0.45, -241, {
        flow: { name: 'cut-spill', x: 688, y: 62, frames: 8, period: 4 },
      }),
      // its bamboo, palm and trees, bent right by the storm in gusts
      standing('cut-near-plants', 0.45, -241, {
        order: 0.451,
        plume: { ...GUSTY, foot: 126 },
      }),
    ],
    // ferns, bamboo and cattails tossed by the wind over the very foot of the screen; the blocks, the
    // stump and the boulder still
    fronts: [
      front('cut-fore-things', 1.3, -694),
      {
        ...front('cut-fore-plants', 1.3, -694),
        plume: { foot: 216, lean: -12, sway: 8, period: 150 },
      },
    ],
    cutAt: RIDE_CUT,
    ambient: [],
  },
  cave: {
    // through the window in the far wall, the hill's next hall: a fall, and a raiders' boat far out
    plate: { name: 'cave-gallery', parallax: 0.15, shiftX: 22 },
    grade: { multiply: ['umber', 0.14] },
    layers: [
      standing('cave-gallery-lake', 0.15, 0, {
        flow: { name: 'cave-gallery-live', x: 296, y: 40, frames: 8, period: 8 },
      }),
      standing('cave-hall', 0.3, -6),
      standing('cave-vault', 0.5, 0),
      standing('cave-shore', 0.8, 0),
    ],
    fronts: [front('cave-rocks', 1.2, 0)],
    cutAt: RIDE_CUT,
    ambient: [],
  },
  terraces: {
    plate: { name: 'sky-break', parallax: 0.03 },
    // the glow is laid in three bands of rows: any stronger and their edges show on this pale sky
    grade: { multiply: ['silver', 0.06], sun: ['paleGold', 0.04, 'left'] },
    layers: [
      // the plate's own sky (its stretch starts 150 before the zone), once the slate deck has come over it
      still('terraces/sky-slate', 0.03, -4.5, { fadeIn: [400, 690] }),
      still('terraces/plain', 0.08, -10, { ripple: { top: 148, amount: 1, period: 90 } }),
      // the last of the rain, blown off over the plain as he climbs
      zoneLayer('rain-curtain', 0.07, 0, {
        drift: 0.2,
        order: 0.1,
        fadeOut: [180, 560],
        ride: false,
      }),
      still('terraces/hill', 0.3, 122),
      still('terraces/hill-lit', 0.3, 122, { fadeIn: [500, 690] }),
      // its tower goes into the cloud before the stone frame would stand round it, and comes out of it
      // gold, set so that the camera's last rest sees it whole between the posts of the raiders' gate
      still('terraces/tower', 0.3, 362, { order: 0.301, fadeOut: [390, 480] }),
      still('terraces/tower-lit', 0.3, 362, { order: 0.302, fadeIn: [640, 740] }),
      standing('terraces/treetops', 0.36, 0),
      standing('terraces/near', 0.45, 0, { ripple: { top: 189, amount: 1, period: 100 } }),
      standing('terraces/near-trees', 0.45, 0, {
        order: 0.451,
        plume: { foot: 140, lean: -2, sway: 2, period: 190 },
      }),
    ],
    fronts: [
      {
        ...front('terraces/front', 1.3, 0),
        plume: { foot: 216, lean: -9, sway: 7, period: 170 },
      },
    ],
    cutAt: RIDE_CUT,
    ambient: [],
  },
  court: {
    plate: { name: 'court-sky', parallax: 0.03, shiftX: -12 },
    grade: {
      multiply: ['gold', 0.08],
      sun: ['goldRim', 0.1, 'left'],
      phaseTwo: { multiply: ['gold', 0.12], sun: ['goldRim', 0.18, 'left'] },
    },
    layers: [
      // the storm's rags blown over from the left
      still('court-clouds', 0.031, -12, { drift: 0.05 }),
      still('court-far', 0.08, -20),
      // the tops of the clouds the hill stands over, going by under its edge
      still('court-cloud-tops', 0.1, -40, { drift: 0.03 }),
      standing('court-rim', 0.2, -160, { ripple: { top: 128, amount: 1, period: 90 } }),
      standing('court-near', 0.3, -160, { ripple: { top: 151, amount: 1, period: 76 } }),
      standing('court-near-trees', 0.3, -160, {
        order: 0.301,
        plume: { foot: 142, lean: -5, sway: 2.6, period: 170 },
      }),
      // on the road's own plane but behind who wades: the Yeak stands before them in the fight and
      // on the empty one after it
      standing('court-guards', 1, -160),
      standing('court-guards-water', 1, -160, { ripple: { top: 142, amount: 1, period: 64 } }),
    ],
    // as the flood comes over the causeway the raiders' boat lifts on its rope and the reeds, bent in
    // the wind, go under; its post stands
    fronts: [
      { ...front('court-front-boat', 1.15, -100), bob: 1, floods: { rows: [192, 152], by: -4 } },
      front('court-front-post', 1.15, -100),
      {
        ...front('court-front-reeds', 1.15, -100),
        plume: { foot: 216, lean: -6, sway: 5, period: 170 },
        floods: { rows: [192, 152], by: 9 },
      },
    ],
    ambient: [],
    phaseTwo: [],
    afterBoss: [],
    // the tower, the pier and the shear legs, as they darken with the sky in his last move
    roadDusk: 'court-road-dusk',
    // the cloud is lit through as he bows
    daybreak: {
      plate: { name: 'court-dawn', parallax: 0.03, shiftX: -12 },
      grade: { multiply: ['gold', 0.04], sun: ['goldRim', 0.14, 'left'] },
      thin: ['court-clouds'],
      // and the last of the rain, lit as the motes are, is over
      quench: ['mote'],
      fade: 180,
    },
  },
};
