import { JUNGLE_ROAD } from './17-koh-ker-road.js';
import { THE_MOAT } from './17-koh-ker-moat.js';
import { LOWER_TIERS } from './17-koh-ker-tiers.js';
import { UPPER_TIERS } from './17-koh-ker-upper.js';
import { withNoses } from './17-koh-ker-ground.js';
import { band, inWall, piers } from './17-koh-ker-walls.js';

// the jungle pyramid, always going up into the storm: out of a laterite rest house along the cart
// road through the outer ruins, across the moat and through the Red Gate, up the pyramid on the
// raiders' treadwheel hoist, up its tiers on a looted pedestal on a derrick's hook while the trees
// fall away below, and onto the bare top under the raiders' crane, where the Stone Breaker waits
// as the storm breaks (build spec, concepts/stages/koh-ker/). The Rust Colossus's body stands in
// for Me Thmor until his own frames are drawn. Preah Vihear ends in open air, so Koh Ker opens on
// a building of its own
export const KOH_KER = {
  name: 'Koh Ker',
  theme: 'kohKer',
  lakeProps: 'kohKer',
  boss: 'thmor',
  reinforcements: ['knife', 'assassin', 'scrapper'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  entry: 'kohKerEntryDoorOut',
  endWall: 'kohKerDoor',
  zones: [
    JUNGLE_ROAD,
    THE_MOAT,
    LOWER_TIERS,
    UPPER_TIERS,
    withNoses(
      {
        boss: 'thmor',
        label: 'The Summit',
        scene: 'summit',
        tiles: 'kk-top',
        // the fight's level run, and the plinth before the sanctuary, walked up
        ground: [
          [-300, 16],
          [120, 16],
          [120, 32],
          [168, 32],
          [168, 16],
          [288, 16],
          [288, 24],
          [304, 24],
          [304, 32],
          [560, 32],
        ],
        moats: [[-96, 96, 'air']],
        platforms: [
          { at: 4, width: 92, top: 16, kind: 'kkPedestalRest' },
          // the crane's rope drum in its cradle stands on the hatch, a second step up to the block
          { at: 126, width: 36, top: 48, kind: 'kkWinchDrum' },
          { at: 170, width: 32, top: 72, kind: 'kkHangBlock' },
          { at: 244, width: 32, top: 72, kind: 'kkHangBlock' },
        ],
        dress: [
          // under the walk line: the cornice's small teeth in its shade, a drain, lichen and sockets
          ...band('top-dentils', [120, 560], 25),
          ...inWall('top-drain', [[230, 52]]),
          ...inWall('top-lichen-a', [
            [180, 40],
            [340, 44],
          ]),
          ...inWall('top-socket', [
            [200, 52],
            [310, 40],
          ]),
          ...piers('top-buttress', 32, [200, 330, 460]),
          [186, 'summit-crane', 'behind'],
          [226, 'sm-pedestal', 'behind'],
          // the paving's torn left end over the open air (a raise over the air's bed)
          [87, 'top-edge', 104],
          [96, 'sm-lantern'],
          [144, 'sm-hatch'],
          [186, 'sm-rubble'],
          [214, 'tp-chain'],
          [250, 'tp-slab'],
          [336, 'sm-rack', 'behind'],
          [372, 'tp-lichen'],
          [404, 'sm-crate'],
          [440, 'sm-bell', 'behind'],
          [470, 'tp-grass-wind'],
          [500, 'tp-feather-b'],
          [520, 'sm-lantern'],
          [548, 'sm-lantern'],
        ],
      },
      'top',
    ),
  ],
};
