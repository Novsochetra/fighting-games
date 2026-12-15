import { BREAKABLE_KINDS } from '../../../../src/data/lake-hazards.js';
import { LAKE_PROP_SETS, LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { TILE } from '../../../../src/render/tiles/tile-cells.js';
import { placeHanger } from '../../../../src/render/tiles/tile-dress.js';
import { isLive, tilePlatforms } from '../../../../src/render/tiles/tile-stretches.js';
import { KINDS } from './object-kinds.js';

// the things a mission's scene shows that its zones' lists place, each with the box the game draws
// it in and the picture that box shows (`mask`), so a click lands on what is drawn there and not on
// the air around it; `layer` is the order the game draws them in, the highest on top
const LAYERS = { walls: 0, behind: 1, deck: 2, dress: 3, live: 4, art: 5, breakable: 6, fence: 7 };
// a deck the game draws by another means (a lift, a boat) is picked by its walk line
const LINE = 6;

const refOf = (zone, list, index) => ({ zone, list, index });

function thing(spec, ref, { box, mask = null, layer }) {
  const entry = spec.zones[ref.zone][ref.list][ref.index];

  return {
    key: `${ref.zone}/${ref.list}/${ref.index}`,
    ref,
    entry,
    name: KINDS[ref.list].name(entry),
    box,
    mask,
    layer,
  };
}

function layerOf(placed) {
  if (placed.behind) {
    return LAYERS.behind;
  }

  return isLive(placed) ? LAYERS.live : LAYERS.dress;
}

// a zone's dressing is its own pieces and then its covers' pictures, in that order
function dressOf(spec, { zone, zoneIndex, road }) {
  const own = spec.zones[zoneIndex].dress?.length ?? 0;

  return zone.tiles.dress.flatMap((dress, i) => {
    const placed = road.pieces[dress.name]?.ready ? placeHanger(dress, road) : null;
    if (!placed) {
      return [];
    }

    const { art, left, top, reach } = placed;
    const ref = i < own ? refOf(zoneIndex, 'dress', i) : refOf(zoneIndex, 'covers', i - own);
    const layer = layerOf(placed);
    const box = { left, top, width: art.image.width, height: reach };

    return [thing(spec, ref, { box, mask: { image: art.image, sx: 0, sy: 0 }, layer })];
  });
}

function wallsOf(spec, { zone, zoneIndex }) {
  return ['blocks', 'backs'].flatMap((list) =>
    zone.tiles[list].map((wall, i) => {
      const box = {
        left: wall.from,
        top: wall.top,
        width: wall.to - wall.from,
        height: wall.bottom - wall.top,
      };

      return thing(spec, refOf(zoneIndex, list, i), { box, layer: LAYERS.walls });
    }),
  );
}

// the entries of a list each zone writes, laid out one zone after another, back to their zones
function byZone(spec, list, laid) {
  let index = 0;

  return spec.zones.flatMap((zone, zoneIndex) =>
    (zone[list] ?? []).map((_, i) => ({ ref: refOf(zoneIndex, list, i), laid: laid[index++] })),
  );
}

function deckBox(deck, art) {
  if (art?.ready && !art.ride) {
    const left = Math.round(deck.x + (deck.width - art.image.width) / 2);
    const box = { left, top: deck.y - art.walk, width: art.image.width, height: art.image.height };

    return { box, mask: { image: art.image, sx: 0, sy: 0 }, layer: LAYERS.art };
  }

  const depth = deck.kind === 'tile' ? (deck.depth ?? TILE) : LINE;

  return {
    box: { left: deck.x, top: deck.y, width: deck.width, height: depth },
    layer: LAYERS.deck,
  };
}

function spriteThing(spec, { ref, laid }, { sheets, name, frame, layer }) {
  const sprite = LAKE_SPRITES[name];
  const box = {
    left: Math.round(laid.x) - sprite.anchorX,
    top: Math.round(laid.y) - sprite.anchorY,
    width: sprite.frameWidth,
    height: sprite.frameHeight,
  };
  const image = sheets?.ready[name] ? sheets.images[name] : null;
  const mask = image ? { image, sx: frame * sprite.frameWidth, sy: 0 } : null;

  return thing(spec, ref, { box, mask, layer });
}

function roadThings(spec, { mission, view, tiles }) {
  const names = LAKE_PROP_SETS[mission.lakeProps ?? 'lake'];
  const sheets = view.lakeSheets;
  const decks = byZone(spec, 'platforms', mission.terrain.platforms).map(({ ref, laid }) =>
    thing(spec, ref, deckBox(laid, tiles?.decks?.[laid.kind])),
  );
  const breakables = byZone(spec, 'breakables', mission.breakables).map((found) =>
    spriteThing(spec, found, {
      sheets,
      name: names.breakables,
      frame: BREAKABLE_KINDS[found.laid.kind]?.frame ?? 0,
      layer: LAYERS.breakable,
    }),
  );
  const fences = byZone(spec, 'fences', mission.fences).map((found) =>
    spriteThing(spec, found, { sheets, name: names.fence, frame: 0, layer: LAYERS.fence }),
  );

  return [...decks, ...breakables, ...fences];
}

export function sceneObjects({ spec, mission, view, picks }) {
  const tiles = view?.backdrops[mission.theme]?.tiles ?? null;
  const masses = tiles ? tilePlatforms(mission.terrain, { from: -Infinity, to: Infinity }) : [];
  const zoneThings = mission.zones.flatMap((zone, zoneIndex) => {
    if (!zone.tiles || !tiles) {
      return [];
    }

    const road = {
      terrain: mission.terrain,
      masses: [...zone.tiles.blocks, ...masses],
      pieces: tiles.dress,
    };

    return [...dressOf(spec, { zone, zoneIndex, road }), ...wallsOf(spec, { zone, zoneIndex })];
  });
  const things = [...zoneThings, ...roadThings(spec, { mission, view, tiles })];

  return things
    .filter((found) => picks.has(found.ref.list))
    .map((found) => ({ ...found, ref: { ...found.ref, doc: mission.index } }));
}
