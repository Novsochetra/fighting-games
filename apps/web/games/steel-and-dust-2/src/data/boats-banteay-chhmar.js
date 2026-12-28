// Banteay Chhmar's boats on its moat, spread into BOAT_KINDS. The stone war boat comes for the heroes,
// carries them over and goes back into the wall (`crosses`, sim/hazards/war-boat.js); a second stone
// boat brings the wall's soldiers and waits for their light to come home to its niches (`stays`,
// `niches`); the raiders come on a bamboo raft that drifts off and a plank skiff that founders. The
// stone boats are drawn by render/scene/bc-boats/ (`drawn`) and no blow sinks them (`stone`)
const DOWN_FRAMES = 4;

const craft = (kind, name, boat) => {
  const { width, deckLeft, topY } = boat;

  return {
    [kind]: { file: `${name}.png`, bowOver: 4, crew: 2, ...boat },
    [`${kind}Wreck`]: { file: `${name}-wreck.png`, width, deckLeft, topY },
    [`${kind}Down`]: { file: `${name}-down.png`, frames: DOWN_FRAMES, width, deckLeft, topY },
  };
};

export const BANTEAY_CHHMAR_BOATS = {
  bcWarBoat: {
    file: 'bc-warboat.png',
    width: 192,
    deckLeft: 30,
    topY: 64,
    speed: 0.3,
    calm: true,
    ownWater: true,
    stone: true,
    drawn: 'war',
    crosses: true,
    // the carved canopy over her after half is a second deck, a jump up from the first
    roofs: [[50, 64, 48]],
    carriesAir: true,
  },
  bcSoldierBoat: {
    file: 'bc-soldierboat.png',
    width: 96,
    deckLeft: 33,
    topY: 47,
    crew: 3,
    // a high-sided boat beyond the heroes' own: her soldiers step down onto it, and her niches show
    // over its far rail
    lane: 28,
    bowOver: -2,
    stays: true,
    stone: true,
    calm: true,
    ownWater: true,
    drawn: 'soldier',
    leaveSpeed: 1.3,
    // the middle of each niche from the deck's left end, and its foot under the deck
    niches: { middles: [19, 48, 77], foot: 17 },
  },
  ...craft('bcRaft', 'bc-raft', { width: 80, deckLeft: 8, topY: 16, leaveSpeed: 0.45 }),
  ...craft('bcSkiff', 'bc-skiff', { width: 68, deckLeft: 14, topY: 16, poled: true }),
};

export const CROSSING = {
  // how far out on the moat the war boat first shows, and how it comes in: fast, then slowing
  comeFrom: 240,
  comeSpeed: 2,
  comeSlow: 40,
  comeLeast: 0.5,
  // one hero aboard waits this long for the other before the boat casts off
  grace: 240,
  // its pace once the last wave is beaten
  homeSpeed: 0.55,
  backSpeed: 0.6,
  backTicks: 48,
  turnTicks: 120,
};
