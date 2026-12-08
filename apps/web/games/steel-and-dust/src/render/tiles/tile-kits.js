import { loadBackdropImage } from '../scene/backdrop-image.js';

const picture = (loaders, folder, file) => loadBackdropImage(loaders, `${folder}/${file}.png`);

// a kit is { name, depthShade, depthMax, rim, backShade }: its atlas and how its courses are laid
function loadKits(loaders, spec) {
  return spec.tileKits.map((kit) => {
    const { name, ...shading } = kit;

    return [name, Object.assign(picture(loaders, spec.folder, `kit-${name}`), { shading })];
  });
}

// a piece of dressing may wake (`awake`, its picture while the zone's boss is up)
function loadDress(loaders, spec) {
  return Object.entries(spec.dress ?? {}).map(([name, place]) => {
    const piece = picture(loaders, spec.folder, place.file ?? `dress/${name}`);
    const awake = place.awake ? picture(loaders, spec.folder, place.awake) : null;

    return [name, Object.assign(piece, place, { awake })];
  });
}

function loadDecks(loaders, spec) {
  return Object.entries(spec.decks ?? {}).map(([name, deck]) => [
    name,
    Object.assign(picture(loaders, spec.folder, deck.file), deck),
  ]);
}

// a road's tile kits (`tileKits`, one atlas each, `kit-<name>.png`), the back walls' own paintings
// (`backTextures`), the dressing set on them by hand (`dress`: `dress/<name>.png` or its own
// `file`, with its `anchor`, `lit` flames and whether it stands `behind` the ground) and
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
    decks: Object.fromEntries(loadDecks(loaders, spec)),
    createCanvas: loaders.createCanvas,
    laid: new WeakMap(),
  };
}

export function tilePieces(tiles) {
  if (!tiles) {
    return [];
  }

  const awake = Object.values(tiles.dress).map((piece) => piece.awake);
  const tables = [tiles.kits, tiles.dress, tiles.backs, tiles.decks];

  return [...tables.flatMap((pieces) => Object.values(pieces)), ...awake].filter(Boolean);
}
