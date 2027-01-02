import { TONLE_SAP_KINDS } from './tonle-sap-breakables.js';

export const DRIFT_LOG = {
  speed: -1.3,
  first: 300,
  every: 520,
  // it strikes feet on a deck: whoever has jumped clear of its top lets it pass under
  halfWidth: 26,
  height: 14,
  bob: 1.5,
  bobRate: 0.09,
  hero: {
    damage: 10,
    knockback: [2.8, -2.6],
    knockAway: true,
    hitstop: 6,
    hitstun: 22,
  },
  sweepBonus: 50,
  // a raider on its feet sees the log coming and hops it this far ahead of its leading end, so
  // only one the hero has stunned is swept off; it hops a little against the log to clear it
  // sooner, but not so far that it lands off its deck
  hopAhead: 14,
  hopVy: -5.8,
  hopSpeed: 0.9,
};

export const FENCE = {
  halfWidth: 8,
  // further past the stakes than any step, dash or knockback carries a fighter in one tick
  reach: 24,
  hits: 3,
  // a blow is counted once, however long its swing lasts
  cooldown: 10,
  shake: 8,
};

const JAR = { hits: 1, halfWidth: 9, height: 26, loot: ['coin', 'coin', 'coin'] };
const SACK = { hits: 1, halfWidth: 12, height: 18, loot: ['apple', 'coin', 'coin'] };
const BASKET = { hits: 1, halfWidth: 15, height: 22, loot: ['coin', 'coin', 'apple'] };

// `frame` is the whole one in breakables.png, or in the kind's own `sheet`; the broken one follows it
export const BREAKABLE_KINDS = {
  jar: { frame: 0, ...JAR },
  // the same jar out in the rain, wet and dull; only Phnom Da's sheet has it
  rainJar: { frame: 8, ...JAR },
  // a lotus bud of stone off the old canal's pier; only Phnom Da's sheet has it
  finial: { frame: 22, ...JAR, halfWidth: 8, height: 22 },
  crate: { frame: 2, hits: 1, halfWidth: 15, height: 24, loot: ['apple', 'coin', 'coin'] },
  basket: { frame: 4, ...BASKET },
  // bottle traps of split bamboo and a net heaped by them; only Phnom Da's sheet has them
  fishTraps: { frame: 12, ...BASKET },
  // three jars of three makes in smoked bamboo, for the cave; only Phnom Da's sheet has it
  jarRack: { frame: 14, ...BASKET },
  // the quarry's own, only on Phnom Da's sheet: a rack of saws, wedges and rope, a trough cut from
  // one block, a splitter's wedges on their slab and the smith's charcoal
  toolRack: { frame: 24, ...BASKET },
  trough: { frame: 26, ...JAR, halfWidth: 14, height: 15 },
  wedges: { frame: 28, ...JAR, halfWidth: 12, height: 18 },
  charcoal: { frame: 30, ...SACK, halfWidth: 11 },
  // two of the raiders' crates with a bronze bowl on them and a sack; only Phnom Da's sheet has them
  bowlCrates: { frame: 32, ...BASKET },
  // the crate on its bamboo raft in the cave's sump; only Phnom Da's sheet has it
  raftCrate: { frame: 16, hits: 1, halfWidth: 14, height: 26, loot: ['apple', 'coin', 'coin'] },
  barrel: { frame: 6, hits: 2, halfWidth: 9, height: 22, loot: ['coin', 'coin', 'coin', 'gem'] },
  // the rice sack sits where a road's own sheet has the barrel
  sack: { frame: 6, ...SACK },
  // a bundle of split wood, only on Phnom Kulen's sheet
  firewood: { frame: 6, ...SACK, halfWidth: 14, height: 21 },
  // the raiders' own, their cloth dyed in bands; only Phnom Da's sheet has them
  riceSacks: { frame: 10, ...SACK },
  // sheaves of ripe rice and gourds hung over the fields' watch rail; only Phnom Da's sheet has it
  riceRail: { frame: 34, ...BASKET },
  // the raiders' camp in the fields: seed baskets and a rolled mat, two sacks beside a basket
  seedBaskets: { frame: 18, ...BASKET },
  sackBasket: { frame: 20, ...SACK, halfWidth: 14 },
  // on Sambor Prei Kuk's sheet alone
  pot: { frame: 8, hits: 1, halfWidth: 11, height: 22, loot: ['coin', 'coin', 'coin'] },
  gourds: { frame: 10, hits: 1, halfWidth: 16, height: 28, loot: ['apple', 'apple', 'coin'] },
  // only Neak Pean's sheet has this second crate, so that no two alike stand on one screen
  openCrate: { frame: 8, hits: 1, halfWidth: 15, height: 24, loot: ['apple', 'coin', 'coin'] },
  ...TONLE_SAP_KINDS,
};

export const BREAKABLE = { cooldown: 10, shake: 8, score: 50 };

export const FALLING_PLANKS = {
  width: 64,
  shake: 50,
  fall: 0.25,
  gone: 60,
  fallBonus: 200,
};

export const GYRO = {
  // its rotor clear of the HUD along the top, the wave's box under the clock too
  y: 82,
  speed: 1.3,
  first: 700,
  every: 900,
  bombs: 3,
  // the first bomb waits until it is `inset` onto the screen
  bombEvery: 46,
  inset: 70,
  rotorTicks: 2,
  halfWidth: 26,
  halfHeight: 20,
  downBonus: 500,
  sinkSpeed: 1.6,
  // every second pass comes in low, in reach of a jumping blow; two blows bring it down
  lowY: 112,
  toughness: 2,
  // from the third pass on it carries one bomb more
  laterBombs: 4,
  laterFrom: 2,
  smokeEvery: 5,
};

export const BOAT_WRECK = {
  hits: 3,
  cooldown: 12,
  // the hull a blow can reach, from this far over the deck down past the waterline
  hullTop: 16,
  sinkSpeed: 0.4,
  under: 48,
  bonus: 300,
};

// the fire a bomb leaves on a deck: it burns a fighter standing in it, so its flames mean something
export const DECK_FIRE = { halfWidth: 9, height: 22 };

export const BOMB = {
  gravity: 0.11,
  halfSize: 7,
  batSpeed: [3.2, -4.6],
  reach: 24,
  rise: 44,
  fireTicks: 120,
  hero: {
    damage: 16,
    knockback: [2.8, -4],
    knockdown: true,
    knockAway: true,
    hitstop: 8,
    hitstun: 26,
  },
  raiderBonus: 150,
};
