// the pieces Koh Ker's zones are set with by hand (`dress` and `covers` in a zone), in
// assets/backdrops/koh-ker/dress/, cut at game size by concepts/stages/koh-ker/scripts/ (kk_dress.py
// and kk_setpieces.py): the small things of each zone (`rd-` the Jungle Road, `mt-` the Moat, `tr-`
// the Lower Tiers, `tp-` the Upper Tiers, `sm-` the Summit, `ob-` low obstacles), the covers a
// raider hides behind and the set pieces that stand behind the fighters
import { KOH_KER_MOTION } from './koh-ker-motion.js';

const words = (text) => text.split(' ');

const PIECES = [
  ...words('mt-egret mt-monitor shoring'),
  ...words('tier-niche tier-drain top-niche wall-crack-a wall-crack-b'),
  ...words('giant-tree oxen-0 oxen-1 bale-sledge block-stack brick-stump derrick doorway'),
  ...words('drum-roped drum-stack fallen-trunk feet-pedestal fig-basin fig-blocks grand-stair'),
  ...words('hoist-foot hoist-head lattice-crane lean-to mast nest-stump red-gate roller-cart'),
  ...words('scaffold-tower sort-table spirit-house stone-planter summit-crane tarp-shelter'),
  ...words('tarped-pedestal tool-rack treadwheel tripod-crane wicker-crate'),
  ...words('moat-drain moat-moss-a moat-moss-b'),
  ...words('cover-blocks cover-blocks-b cover-bricks cover-cart cover-crate cover-lintel'),
  ...words('cover-mound cover-shrine cover-stack cover-windbreak'),
  ...words('mt-arum mt-basin mt-bricks mt-candles mt-colonette mt-column mt-driftwood mt-drum'),
  ...words('mt-feet mt-fishpot mt-fragment mt-frog mt-garland-a mt-garland-b mt-incense'),
  ...words('mt-kerbstone mt-lantern mt-lotus mt-mooring mt-reeds mt-shells mt-spears mt-stone'),
  ...words('ob-barrow ob-basin ob-drums ob-stump'),
  ...words(
    'rd-anthill rd-bricks rd-candles rd-cookfire rd-drygrass rd-fern rd-finial rd-funguslog rd-root-shelf',
  ),
  ...words('rd-grass rd-lamp rd-leaves rd-mushrooms rd-offering rd-orchid rd-pebbles rd-post'),
  ...words('rd-pot rd-rope rd-stump rd-wheel'),
  ...words('sm-bell sm-block sm-crate sm-hatch sm-lantern sm-pedestal sm-rack sm-rubble'),
  ...words('tp-bell tp-bowl tp-cairn tp-candles tp-chain tp-chunk tp-crates tp-feather-a'),
  ...words('tp-feather-b tp-grass tp-jar tp-lantern tp-lantern-lit tp-lichen tp-lump tp-nest'),
  ...words('tp-sack tp-slab tp-stub tp-tarp tp-tuft tp-twigs'),
  ...words('tr-block tr-broom tr-chips tr-chisels tr-crate tr-fern tr-gourd tr-grass tr-hangtuft'),
  ...words('tr-lantern tr-leaves tr-lichen tr-mallet tr-moss tr-nest tr-poles tr-prybar tr-rope'),
  ...words('tr-sapling tr-sawhorse tr-tuft tr-weed'),
  ...words('gecko tier-crowbar top-socket'),
  ...words('tier-socket-a tier-socket-b tier-lichen-a tier-lichen-b top-lichen-a top-lichen-b'),
  ...words('tier-figroots-a tier-figroots-b rd-inset-roots-a rd-inset-roots-b'),
  ...words('rd-inset-boulder rd-inset-block rd-inset-burrow'),
  ...words('contact-16 contact-24 contact-32 contact-48 pool-amber halo-amber'),
  ...words('top-drain top-niche-nest top-cornice dapple-a dapple-b dapple-c'),
  ...words('ride-cornice-tier ride-cornice-top ride-cornice-summit ride-roots bank-joint'),
  ...words('ride-roots-a ride-roots-b ride-roots-c top-streak-a top-streak-b top-gap tr-vine grit'),
  ...words('gully-back'),
];

const animated = (names, period) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
});

// a tuft bending in the wind and back, its frames 0, 1, 2, 1
const windBent = (name, period) => ({
  [`${name}-wind`]: animated(
    [0, 1, 2, 1].map((frame) => `${name}-wind-${frame}`),
    period,
  ),
});

const PLACED = {
  // the leaf cape's tuft over a cover a raider hides behind: at rest, twitching, shaking as he
  // gathers himself (the hiding wave's tell), and the leaves he bursts out of it with
  'tell-tuft': animated(['tell-tuft-0', 'tell-tuft-1', 'tell-tuft-2'], 10),
  'tell-flush': animated(['tell-flush'], 8),
  // the looters' oxen grazing by their cart, which stands before them (heads up a while after a
  // raider bursts out of cover)
  oxen: { file: 'dress/oxen-0', awake: 'dress/oxen-1', wakes: 'flush' },
  'mt-lotus': animated(['mt-lotus-0', 'mt-lotus-1'], 40),
  'mt-ripple': animated(['mt-ripple-0', 'mt-ripple-1', 'mt-ripple-2'], 14),
  'mt-foam': animated(['mt-foam-0', 'mt-foam-1'], 8),
  dragonfly: animated(['dragonfly-0', 'dragonfly-1'], 6),
  ...windBent('tp-grass', 7),
  ...windBent('tp-tuft', 7),
  ...windBent('tr-grass', 30),
  ...windBent('tr-tuft', 30),
  parakeet: {
    ...animated(['parakeet-0', 'parakeet-1', 'parakeet-2'], 4),
    flies: { dx: -1.2, dy: -1.6, ticks: 50 },
  },
  'cover-cart': { live: true },
  // the flames of the candles, the lamps and the cook fire, and the spout pouring into the moat
  ...Object.fromEntries(
    ['rd-candles', 'rd-lamp', 'rd-cookfire', 'mt-candles', 'tp-candles'].map((name) => [
      name,
      animated([name, `${name}-1`], 9),
    ]),
  ),
  spout: animated(['spout-0', 'spout-1', 'spout-2', 'spout-3'], 8),
  // the pyramid's first wall and the hoist's towers on the Moat's last screen, as the hoist's
  // ride carries them on up (koh-ker-rides.js), behind the ground so their feet go under it
  'court-shaft': { file: 'shaft-low', anchor: 'left', behind: true },
  'court-shaft-corner': { file: 'shaft-corner-tier', anchor: 'left', behind: true },
  'court-tower-left': { file: 'shaft-tower-left', anchor: 'left', behind: true },
  'court-tower-right': { file: 'shaft-tower-right', anchor: 'left', behind: true },
  'shaft-tower-foot': { anchor: 'left', behind: true },
  // and the wall the pedestal climbs, on the Lower and Upper Tiers' last screens
  'tier-shaft': { file: 'shaft-low', anchor: 'left', behind: true },
  'tier-shaft-corner': { file: 'shaft-corner-tier', anchor: 'left', behind: true },
  'top-shaft': { file: 'shaft-high', anchor: 'left', behind: true },
  'top-shaft-corner': { file: 'shaft-corner-top', anchor: 'left', behind: true },
  // the midday sun's short shadows, falling down to the right from their top-left corner
  ...Object.fromEntries([16, 32, 48, 64, 96].map((size) => [`shade-${size}`, { anchor: 'left' }])),
  // a puff of dust off the torn facing or a deck every two seconds, and incense rising
  dust: animated(['dust-0', 'dust-1', 'dust-2', 'dust-3', ...Array(8).fill('dust-none')], 10),
  incense: animated(['incense-0', 'incense-1', 'incense-2'], 12),
  // the gully's earth carried on over its first step, behind the fighters
  'gully-back-end': { behind: true, anchor: 'left' },
  // the raiders' planked hatch is the Summit's step: its plank top on the step's walk line
  'sm-hatch': { sink: 6 },
  ...KOH_KER_MOTION,
};

// the small things of a zone carry their contact shadow in a last row of their own and blades of
// the zone's grass over their foot (autotile/at_dress.py): they stand that row and 2 px more into
// the grass of the autotile tops
const GROUND_SINK = 3;
const grounded = (name) =>
  /^(rd|mt|tr|tp|sm)-/.test(name) &&
  !/^(rd-inset|mt-lotus|mt-ripple|mt-foam|tr-hangtuft|sm-hatch)/.test(name);

export const KOH_KER_DRESS = Object.fromEntries(
  Object.entries({ ...Object.fromEntries(PIECES.map((name) => [name, {}])), ...PLACED }).map(
    ([name, place]) => [name, grounded(name) ? { sink: GROUND_SINK, ...place } : place],
  ),
);

// the decks a fighter stands on that are not the tile kit, drawn from their pictures in decks/
// (cut by kk_decks.py) with the row their tops are walked on; a hung one gives a little underfoot
const deck = (walk, sink = 0) => ({ walk, sink });

export const KOH_KER_DECKS = Object.fromEntries(
  Object.entries({
    kkTrunk: deck(5),
    kkLintel: deck(0),
    kkScaffold: deck(0),
    kkScaffoldTall: deck(0),
    kkHang1: deck(120, 2),
    kkHang2: deck(121, 2),
    kkHangBlock: deck(120, 1),
    kkBambooLow: deck(1, 1),
    kkBambooHigh: deck(1, 1),
    kkRoofSlab: deck(2),
    kkWinchDrum: deck(0),
  }).map(([name, place]) => [name, { file: `decks/${name}`, ...place }]),
);

// the pedestal left hanging at a terrace's edge once it has carried the heroes up: the ride draws
// it, the deck is only where they stand on its top
KOH_KER_DECKS.kkPedestalRest = { file: 'pedestal', walk: 30, ride: true };
