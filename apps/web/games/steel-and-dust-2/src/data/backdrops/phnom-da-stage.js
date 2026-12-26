import { byDeck, playing, sinking } from './phnom-da-ride-layers.js';
import { FLOCK } from './phnom-da-flock.js';

// the raiders' roped stage up the last wall, out of doors: the terraces sink, he goes up through the
// storm's cloud, more than a screen of it, and comes out over its tops into the gold sky, where the
// summit comes down with its flood let out down the wall by its drains; the middle of the stage stands
// on the screen's column 36 as it arrives, over the open water at the causeway's end
const WALL = 200;
const WING = 340;
const at = byDeck(36);

// the summit's flood stands behind a low weir along the wall's top, and goes over it down the hill's
// side left of the corner, into the cloud: all of it goes under the screen's foot as he comes up
// beside the court
const toTheWeir = sinking({ travel: 216 + WALL, last: 60, over: 21 });

export const PD_SCAFFOLD_TOP = {
  carrier: {
    name: 'ride/stage',
    top: 60,
    ropes: [29],
    rope: 'ride/hoist-rope',
    ropeTop: 66,
    sway: { amount: 2, period: 110 },
    restSway: { amount: 1, period: 340 },
  },
  cue: 'halo',
  lotus: false,
  carryFronts: 'clear',
  daylight: false,
  openAir: true,
  carryLayers: true,
  panned: true,
  // the cloud covers all the open air here, so neither zone's sky is ever seen beside the other's
  skyFade: [0.525, 0.555],
  // the summit's picture ends 64 rows under its walk line, behind the weir
  kitCourses: 4,
  ambient: [
    { ...FLOCK, plane: 'front', period: 300, y: 60, during: [0.1, 1.01] },
    {
      kind: 'leaves',
      color: 'petals',
      plane: 'front',
      count: 9,
      drift: 0,
      wind: 0.7,
      during: [0.3, 1.01],
    },
  ],
  shaft: {
    height: WALL,
    seams: false,
    layers: [
      // the wood below comes out of low mist before the foot of the hill's far wall, as that sinks
      { name: 'ride/stage-mist', from: -258, parallax: 0.06, fade: [0.03, 0.2, 2, 3] },
      ...toTheWeir(at(-22 - WING, { name: 'ride/stage-wing', from: WALL - 104 })),
      ...toTheWeir(at(-22, { name: 'ride/stage-wall' })),
      at(32, { name: 'ride/stage-wall-low', from: -216, join: true }),
      ...toTheWeir(at(-22, { ...playing('stage-spill', 4), from: WALL - 160, join: true })),
      ...toTheWeir(at(-22 - WING, { name: 'ride/stage-kerb', from: WALL, join: true })),
      ...toTheWeir(at(-22 - WING, { ...playing('stage-weir', 4), from: WALL - 96, join: true })),
      ...toTheWeir(at(-22 - WING, { name: 'ride/stage-cloud', from: 96, join: true })),
      // the storm's torn belly, nearer and so quicker, reaches him first and lies over the rest of it
      at(-22 - WING, { name: 'ride/stage-cloud-under', from: 130, parallax: 1.85, join: true }),
      { name: 'ride/stage-veil', from: 122, parallax: 1.5, front: true },
    ],
  },
};

// the wall's foot behind the stage on the last terrace, its left edge 22 from the stage's middle
export const PD_STAGE_DRESS = {
  'stage-wall-foot': { file: 'ride/stage-wall-foot', behind: true, anchor: 'left' },
};
