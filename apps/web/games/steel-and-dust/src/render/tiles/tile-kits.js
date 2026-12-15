import { loadBackdropImage } from '../scene/backdrop-image.js';
import { olderLayout } from './auto-cells.js';

const picture = (loaders, folder, file) => loadBackdropImage(loaders, `${folder}/${file}.png`);

// an autotile kit (`autotile`, its own `file`) keeps its atlas for the autotile drawer, and lays it
// out once as an older kit for what still asks for the older pieces (rides, falling blocks, walls)
function loadAutoKit(loaders, folder, file) {
  return loadBackdropImage(loaders, `${folder}/${file}.png`, (piece) => {
    piece.atlas = piece.image;
    piece.image = olderLayout(loaders.createCanvas, piece.atlas);
  });
}

// a kit is its name, or { name, depthShade, depthMax, fillCourses } for how its courses are laid;
// a kit with `blocks` lays its ground from one tile of its wall, `block-<name>.png` (block-sheet.js),
// and one with `caps` tops it with `cap-<name>.png` (block-cap.js)
function loadKits(loaders, spec) {
  return spec.tileKits.map((kit) => {
    const { name, file, blocks, caps, ...shading } = typeof kit === 'string' ? { name: kit } : kit;
    const piece = shading.autotile
      ? loadAutoKit(loaders, spec.folder, file ?? `kit-${name}`)
      : picture(loaders, spec.folder, `kit-${name}`);
    const block = blocks ? picture(loaders, spec.folder, `block-${name}`) : null;
    const cap = caps ? picture(loaders, spec.folder, `cap-${name}`) : null;

    return [name, Object.assign(piece, { shading, block, cap })];
  });
}

// a piece of dressing may wake (`awake`, its picture while the zone's boss is up, or a while after
// a raider bursts out of cover with `wakes: 'flush'`) or play
// `frames` (files of one size, a frame every `period` ticks)
function loadDress(loaders, spec) {
  return Object.entries(spec.dress ?? {}).map(([name, place]) => {
    const first = place.frames?.[0];
    const piece = picture(loaders, spec.folder, place.file ?? first ?? `dress/${name}`);
    const awake = place.awake ? picture(loaders, spec.folder, place.awake) : null;
    const frames = (place.frames ?? []).map((file) => picture(loaders, spec.folder, file));

    return [name, Object.assign(piece, place, { awake, frames, dressName: name })];
  });
}

function loadNamed(loaders, spec, table = {}) {
  return Object.entries(table).map(([name, deck]) => [
    name,
    Object.assign(picture(loaders, spec.folder, deck.file), deck),
  ]);
}

// a road's tile kits (`tileKits`, one atlas each, `kit-<name>.png`), the back walls' own paintings
// (`backTextures`), the dressing set on them by hand (`dress`: `dress/<name>.png` or its own
// `file`, with its `anchor`, `sink`, `lit` flames and whether it stands `behind` the ground) and
// the decks drawn from a picture (`decks`: its `file`, the `walk` row its surface is on, how far
// it `sink`s under a fighter); the ground each zone lays from them is drawn once into a picture of
// its own and kept (tile-stretches.js)
export function loadTileKits(loaders, spec) {
  if (!spec.tileKits) {
    return null;
  }

  const backs = (spec.backTextures ?? []).map((name) => [
    name,
    picture(loaders, spec.folder, name),
  ]);

  return {
    kits: Object.fromEntries(loadKits(loaders, spec)),
    backs: Object.fromEntries(backs),
    dress: Object.fromEntries(loadDress(loaders, spec)),
    decks: Object.fromEntries(loadNamed(loaders, spec, spec.decks)),
    createCanvas: loaders.createCanvas,
    laid: new WeakMap(),
  };
}

export function tilePieces(tiles) {
  if (!tiles) {
    return [];
  }

  const awake = Object.values(tiles.dress).flatMap((piece) => [piece.awake, ...piece.frames]);
  const blocks = Object.values(tiles.kits).flatMap((kit) => [kit.block, kit.cap]);
  const tables = [tiles.kits, tiles.dress, tiles.backs, tiles.decks];

  const pieces = [...tables.flatMap((table) => Object.values(table)), ...awake, ...blocks];

  return pieces.filter(Boolean);
}
