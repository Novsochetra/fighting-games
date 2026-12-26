import { loadBackdropImage } from '../backdrop-image.js';

// the row of each picture that lies on the waterline, or where it falls from
export const CLEAR_LINES = {
  flood: 8,
  'flood-back': 4,
  'flood-lap': 3,
  glints: -1,
  'glints-pale': -1,
  ring: 3,
  'splash-l': 37,
  'splash-s': 11,
  wade: 5,
  wake: 8,
  'clear-line': 8,
  'clear-meets': 8,
  'weir-lip': 6,
  'weir-foam': 9,
};

const LAPS = { frames: 4, period: 13 };
const LIGHT = { frames: 8, period: 11 };

// what a clear water is drawn from: how many pictures of each, how long each shows, and whether each
// look (`floodLooks`) has its own; `single`, a file with no number of its own
const PICTURES = {
  flood: { ...LAPS, own: true },
  'flood-back': { ...LAPS, own: true },
  'flood-near': LAPS,
  'flood-lap': LAPS,
  'flood-mirror': { frames: 1, period: 1, single: true },
  'flood-wet': { frames: 1, period: 1, single: true },
  glints: LAPS,
  'glints-pale': LAPS,
  ring: LAPS,
  'splash-l': { frames: 5, period: 1 },
  'splash-s': { frames: 5, period: 1 },
  wade: LAPS,
  wake: LAPS,
  'clear-depth': { frames: 1, period: 1, own: true },
  'clear-shore': { frames: 1, period: 1, own: true },
  'clear-line': { ...LAPS, own: true },
  'clear-meets': { ...LAPS, own: true },
  'lake-floor': { frames: 1, period: 1 },
  'lake-floor-light': LIGHT,
  'shoal-fish': { frames: 12, period: 1 },
  caustics: LIGHT,
  'caustics-bed': LIGHT,
  weir: { frames: 1, period: 1 },
  'weir-lip': { frames: 4, period: 7 },
  'weir-foam': { frames: 4, period: 7 },
};
// drawn going to the right, and turned round for what falls, swims or laps to the left
const TURNED = new Set(['flood-lap', 'wake', 'weir', 'weir-lip', 'weir-foam', 'shoal-fish']);

function turned(createCanvas, image) {
  const { width, height } = image;
  const canvas = createCanvas(width, height);
  const context = canvas.getContext('2d');
  context.setTransform(-1, 0, 0, 1, width, 0);
  context.drawImage(image, 0, 0);

  return canvas;
}

function turnFor(name, { createCanvas }) {
  return (piece) => {
    if (TURNED.has(name)) {
      piece.turned = turned(createCanvas, piece.image);
    }
  };
}

const fileOf = (name, frame) => (PICTURES[name].single ? name : `${name}-${frame}`);

// a road whose water is seen into (`clearWater`) keeps these among its backdrop's `fx`, with what lies
// under it in each scene (`drowned`)
export function loadClear(loaders, { folder, floodLooks = [], drowned = {} }) {
  const setOf = (name, look) =>
    Array.from({ length: PICTURES[name].frames }, (_, frame) =>
      loadBackdropImage(
        loaders,
        `${folder}/fx/${look}${fileOf(name, frame)}.png`,
        turnFor(name, loaders),
      ),
    );
  const names = Object.keys(PICTURES);
  const plain = names.map((name) => [name, setOf(name, '')]);
  const looks = floodLooks.flatMap((look) =>
    names
      .filter((name) => PICTURES[name].own)
      .map((name) => [`${look}-${name}`, setOf(name, `${look}-`)]),
  );

  return {
    clear: true,
    drowned,
    mirrors: new Map(),
    mirrored: null,
    createCanvas: loaders.createCanvas,
    ...Object.fromEntries([...plain, ...looks]),
  };
}

export const clearPieces = (art) =>
  Object.values(art)
    .flat()
    .filter((piece) => piece?.image);

export function clearFrame(art, name, { look = null, tick = 0, frame = null } = {}) {
  const frames = art[`${look}-${name}`] ?? art[name];
  const piece = frames?.[frame ?? Math.floor(tick / PICTURES[name].period) % frames.length];

  return piece?.ready ? piece : null;
}

export function playedFrame(art, name, share) {
  const { frames } = PICTURES[name];

  return clearFrame(art, name, { frame: Math.min(frames - 1, Math.floor(share * frames)) });
}
