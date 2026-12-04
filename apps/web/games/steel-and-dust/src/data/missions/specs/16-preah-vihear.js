import { CLIFF_FOOT } from './16-preah-vihear-foot.js';
import { NAGA_CAUSEWAY } from './16-preah-vihear-causeway.js';
import { GATE_STAIRS } from './16-preah-vihear-stairs.js';
import { tufts } from './16-preah-vihear-life.js';

// the mountain temple, always going up toward the sun: from the forest at the cliff's foot up the
// cliff in the raiders' rope basket, up the stairway of gates and along the naga causeway into the
// wind, up the raiders' scaffold, and out onto the edge at sunset over a sea of clouds, where the
// Kite Lord rides the wind (build spec, concepts/stages/preah-vihear/). The Storm Djinn's body
// stands in for the Kite Lord until his own frames are drawn
export const PREAH_VIHEAR = {
  name: 'Preah Vihear',
  theme: 'preahVihear',
  boss: 'khleng',
  reinforcements: ['knife', 'assassin', 'roller'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  entry: 'kulenGateBroken',
  // the road ends in the air past the edge: its closing wall is a clear picture (`pvOpenEdge`),
  // so nothing of a gate is ever seen there or carried up on the scaffold ride
  endWall: 'pvOpenEdge',
  zones: [
    CLIFF_FOOT,
    GATE_STAIRS,
    NAGA_CAUSEWAY,
    {
      boss: 'khleng',
      label: 'Cliff Edge',
      scene: 'edge',
      tiles: 'pv-edge',
      ground: [
        [-300, 64],
        [96, 64],
        [96, 56],
        [104, 56],
        [104, 48],
        [224, 48],
        [224, 56],
        [232, 56],
        [232, 64],
        [244, 64],
      ],
      moats: [[244, 384, 'air']],
      // the wind blows toward the edge; the boulder and the fallen gable are cover
      wind: {
        strength: 0.5,
        period: 420,
        gust: 120,
        warn: 70,
        cover: [
          [152, 192],
          [216, 244],
        ],
      },
      // the lip of rock jutting out over the clouds
      platforms: [{ at: 240, width: 96, rise: -8, kind: 'tile', depth: 16 }],
      blocks: [[240, 272, 40, 0]],
      // in the Kite Lord's second phase the lip cracks, shakes and falls away into the air
      crumble: { platform: 0, block: 0, below: 0.5, warn: 120 },
      dress: [
        ...tufts('grass-edge', [-80, 0, 90, 176, 252]),
        // the hawk holding in the updraft just past the lip, at the fighters' eye level
        [356, 'hawk-low', 'sky'],
        [0, 'shelf-skirt', -186],
        [30, 'sanctuary'],
        [-110, 'scaffold-head'],
        [-20, 'spirit-house'],
        [34, 'edge-winch'],
        [64, 'weapon-rack'],
        [160, 'edge-boulder'],
        [136, 'lantern-post'],
        [224, 'edge-gable'],
        [226, 'kite-wreck'],
      ],
    },
  ],
};
