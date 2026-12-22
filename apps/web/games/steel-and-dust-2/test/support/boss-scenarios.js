// the bosses' own runs: each boss's kit fought through from its entrance to below 40%, its ultimate
// and after
export const BOSS_SCENARIOS = {
  // Gravel Khan on his own road: his duelist footwork, Crescent Dash, War Horn and, once the bot
  // has worn him below 40%, Khan's Tempest
  khan: {
    boss: 'khan',
    seed: 4321,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
  },
  // the Rust Colossus in the Old Grove: his walk, Spike Line and, below 40%, the Landslide (the bot
  // never keeps far enough away for a Boulder Lob; test/integration/sim/colossus.test.js covers it)
  colossus: {
    mission: 1,
    boss: 'colossus',
    seed: 11,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // Ironhorn at the Bamboo Pass: his rushes, the daze when one meets the wall, the uppercut and,
  // below 40%, the Stampede
  ironhorn: {
    mission: 2,
    boss: 'ironhorn',
    seed: 42,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Cobra Matriarch at the Raider Camp: her coil lash, venom spit and, below half health, the
  // five-glob spray, and below 40% the Hypnotic Gaze holding the hero for her lunge
  cobra: {
    mission: 3,
    boss: 'cobra',
    seed: 1035,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Scorpion Queen in the Ember Woods: her scuttle, Tail Sting, Burrow Ambush (going under
  // twice below half health) and, below 40%, the Hive Swarm's wasps
  queen: {
    mission: 4,
    boss: 'queen',
    seed: 19,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Gnoll Packlord in Firefly Hollow: his darting, Leaping Maul, Pack Call and, below 40%, the
  // Blood Frenzy's five lunges and his panting after (the three-hound call is in gnoll.test.js)
  gnoll: {
    mission: 5,
    boss: 'gnoll',
    seed: 3,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Storm Djinn in Sandstorm Pass: his drifting and whirling away, Thunder Fist, Dust Devil
  // and, below 40%, the Eye of the Storm's waves of lightning (two devils at once is in
  // djinn.test.js)
  djinn: {
    mission: 6,
    boss: 'djinn',
    seed: 7,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Furnace Knight in the Iron Works: his steady walk, Slag Pot and its lava pool, the Fire Flail
  // (its ground burning longer below half health) and, below 40%, the Meltdown's flame lances and
  // his overheating after
  furnace: {
    mission: 7,
    boss: 'furnace',
    seed: 40,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Sand Pharaoh in the Mirage Temple: his gliding and stepping out of the sand at the far end,
  // the Mirage Clones (firing below half health), the Scarab Carpet and, below 40%, the Curse of
  // the Sun with its canopic jars
  pharaoh: {
    mission: 8,
    boss: 'pharaoh',
    seed: 9,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Warden Ox in his fortress: his measured strides, the Chain Hook (missing once, then chopping
  // twice below half health), the Guard Counter parrying the bot's blow and answering it, and below
  // 40% the Executioner's Round and the crack it splits the road with
  ox: {
    mission: 9,
    boss: 'brute',
    seed: 5,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Bayon Guardian at the end of the game: his stomping walk, the Stone Gaze and the Fig Roots,
  // crumbling and reforming at half health, and below 40% the Four Faces
  guardian: {
    mission: 11,
    boss: 'guardian',
    seed: 12,
    ticks: 2700,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'] },
  },
  // the Naga Raja at Angkor Wat: her glides, the Tidal Coil (in pairs below half health), the Seven
  // Heads and, below 40%, the Rainbow Naga and the spent sag after it
  naga: {
    mission: 10,
    boss: 'naga',
    seed: 20,
    ticks: 4800,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3600: ['fill'] },
  },
  // the Crocodile King in his pool at the Tonle Sap's end: his jaws rush (in pairs below half
  // health) and the daze when it misses, the tail whip, and below 40% the death roll
  crocKing: {
    mission: 12,
    boss: 'crocKing',
    seed: 13,
    ticks: 3600,
    sampleEvery: 30,
    renderEvery: 120,
    spawnBossAt: 30,
    scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'] },
  },
};
