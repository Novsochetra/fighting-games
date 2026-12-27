import { HEAVIES } from './heavies.js';
import { JUNGLE_RAIDERS } from './jungle-raiders.js';

// the raiders digging out Sambor Prei Kuk: one carries the bricks off and throws them, one shores up
// the towers with timber and rams with it, and one hauls on ropes, a hero as gladly as a stone
export const TEMPLE_RAIDERS = {
  // one of the trained macaques, up among the great fig's roots with its fruit, which it throws at
  // whoever comes by
  figMonkey: {
    ...JUNGLE_RAIDERS.macaque,
    name: 'Fig Monkey',
    thief: false,
    range: 110,
    ranged: true,
    rangedMove: 'figToss',
    keepAway: [44, 130],
    throwsDown: 130,
  },
  hodman: {
    ...JUNGLE_RAIDERS.roller,
    name: 'Brick Hod',
    sprite: 'hodman',
    hp: 44,
    speed: 0.6,
    rangedMove: 'brickThrow',
    keepAway: [56, 150],
    // from a wall top he throws at whoever is on the road under it (brains/enemy/slinger.js)
    throwsDown: 130,
  },
  shorer: {
    ...HEAVIES.juggernaut,
    name: 'Shore Man',
    sprite: 'shorer',
    material: undefined,
    speed: 0.5,
    range: 26,
    scale: 1.1,
    attackMove: 'beamSwing',
    // he waits his turn under what the timbers hold up (brains/enemy/loiter.js), and rams from
    // further off than others lunge
    loiters: true,
    lunge: true,
    lungeMove: 'ram',
    lungeRange: [44, 118],
  },
  hauler: {
    ...JUNGLE_RAIDERS.vineman,
    name: 'Rope Hauler',
    sprite: 'hauler',
    hp: 40,
    dropsIn: false,
    dropStrip: undefined,
    attackMove: 'hookRake',
    spacing: [70, 130],
    lunge: true,
    lungeMove: 'ropeHook',
    lungeRange: [48, 165],
    // come up on a cart, he fights from its stage for so many hooks, or ticks (hazards/cart-crew.js)
    staysAboard: { hooks: 2, ticks: 210 },
    // loose brick hanging over a hero he pulls down instead (brains/enemy/tug.js)
    tugMove: 'ropeTug',
    // the hook on his rope (hazards/chain-hook.js): where the rope leaves his hands on each frame that
    // holds it, how far short of a hero it stops, and the strips it is drawn from
    hook: {
      fist: {
        3: { ahead: 21, up: 19 },
        4: { ahead: 16, up: 19 },
        5: { ahead: 12, up: 18 },
        10: { ahead: 13, up: 32 },
      },
      bite: 9,
      line: 'rope',
      end: 'grapple',
      size: 1,
      sound: 'swingSpear',
    },
  },
};
