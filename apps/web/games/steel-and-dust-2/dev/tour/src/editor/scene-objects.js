import { placeHanger } from '../../../../src/render/tiles/tile-dress.js';
import {
  isLive,
  tilePlatforms,
  undersidesOf,
} from '../../../../src/render/tiles/stretch-pieces.js';
import { roadThings, toppleThings } from './road-things.js';
import { LAYERS, refOf, thing } from './scene-things.js';
import { WALL_BOXES } from './wall-boxes.js';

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
  return Object.entries(WALL_BOXES).flatMap(([list, boxOf]) =>
    zone.tiles[list].map((wall, i) => {
      const box = { left: wall.from, width: wall.to - wall.from, ...boxOf(wall) };

      return thing(spec, refOf(zoneIndex, list, i), { box, layer: LAYERS.walls });
    }),
  );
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
      masses: undersidesOf(zone, [...zone.tiles.blocks, ...masses]),
      pieces: tiles.dress,
    };

    return [...dressOf(spec, { zone, zoneIndex, road }), ...wallsOf(spec, { zone, zoneIndex })];
  });
  const { topples } = view?.backdrops[mission.theme] ?? {};
  const things = [
    ...zoneThings,
    ...roadThings(spec, { mission, view, tiles }),
    ...toppleThings(spec, { mission, topples }),
  ];

  return things
    .filter((found) => picks.has(found.ref.list))
    .map((found) => ({ ...found, ref: { ...found.ref, doc: mission.index } }));
}
