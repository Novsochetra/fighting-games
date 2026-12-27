const framesOf = (name, order) => order.map((i) => `court/${name}-${i}`);

const upTo = (count) => Array.from({ length: count }, (_, i) => i);

const STANDS = 'road/myna-0';
const LOOKS = 'wall/myna-looks';
const PICKS = 'wall/myna-picks';
const TAKES_WING = [1, 2, 3].map((i) => `road/myna-${i}`);

// what it does by turns while nobody comes, and how near a hero may come before it takes wing
const myna = (rests, near) => ({
  file: rests[0],
  frames: [...rests, ...TAKES_WING],
  period: 5,
  bolts: { near, rests: rests.length, restPeriod: 34, wings: 2 },
});

// one that only a gust of wind startles, and that leaves before it
const startled = (rests, own) => {
  const bird = myna(rests, 0);

  return { ...bird, bolts: { ...bird.bolts, gusts: true, way: -1, ...own } };
};

// the fight's own screen, out of ChatGPT's paintings (`pk_court_painted.py`)
const FIGHT = {
  'garuda-wall': { file: 'court/garuda-wall' },
  'plinth-painted': { file: 'court/plinth-painted', anchor: 'left' },
  'pedestal-painted': { file: 'court/pedestal-painted' },
  'cornice-fallen': { file: 'court/cornice-fallen' },
  'stump-broad': { file: 'court/stump-broad' },
  'floor-painted': { file: 'court/floor-painted', anchor: 'left' },
  // the lamp somebody left burning in the rest house
  'rest-room': {
    file: 'court/rest-room-0',
    frames: framesOf('rest-room', [0, 1, 0, 2, 0, 1, 2]),
    period: 8,
  },
};

// left of it, out of the same paintings (`pk_court_painted_way.py`, `pk_court_painted_terrace.py`)
const WAY_IN = {
  'wall-west': { file: 'court/wall-west', anchor: 'left' },
  'plinth-way': { file: 'court/plinth-way', anchor: 'left' },
  terrace: { file: 'court/terrace', anchor: 'left' },
  'terrace-water': {
    file: 'court/terrace-water-0',
    anchor: 'left',
    frames: framesOf('terrace-water', upTo(4)),
    period: 13,
  },
};

const TURNED = {
  stands: 'court/myna-turned-stands',
  looks: 'court/myna-turned-looks',
  picks: 'court/myna-turned-picks',
};

// the three of them change on one beat, and no two are ever in one pose. One that looks round is much like one that stands,
// so of the two over the fight one always picks
const ALIVE = {
  'court-myna': myna([LOOKS, STANDS, STANDS, LOOKS], 64),
  // they stay for the heroes, and are off before the wind of Krut's wings as he comes; the second looks the other way
  'coping-myna': startled([PICKS, LOOKS, PICKS, STANDS], { after: 0 }),
  'coping-myna-late': startled([TURNED.stands, TURNED.picks, TURNED.looks, TURNED.picks], {
    after: 7,
    rise: 0.8,
  }),
};

export const COURT_DRESS = { ...FIGHT, ...WAY_IN, ...ALIVE };
