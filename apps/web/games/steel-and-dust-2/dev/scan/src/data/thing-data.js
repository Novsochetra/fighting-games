import { PLATFORM_SPRITES } from '../../../../src/data/platform-sprites.js';
import { MISSION_SPECS } from '../../../../src/data/missions/index.js';
import { sceneObjects } from '../../../tour/src/editor/scene-objects.js';
import { LAYERS, byZone } from '../../../tour/src/editor/scene-things.js';
import { layerThings } from './layer-things.js';
import { fileOf } from './picture-data.js';
import { standsOf } from './thing-stands.js';

const LISTS = new Set(['dress', 'covers', 'platforms', 'breakables', 'fences', 'topples']);

// a zone's covers are laid after its own dressing, in one list
function dressOf({ mission, spec }, { zone, list, index }) {
  const own = list === 'covers' ? (spec.zones[zone].dress?.length ?? 0) : 0;

  return mission.zones[zone].tiles.dress[own + index];
}

function standsFor(road, ref, decks) {
  const { mission, backdrop, water } = road;
  if (ref.list === 'platforms') {
    return standsOf.deck(decks.get(`${ref.zone}/${ref.index}`), PLATFORM_SPRITES);
  }

  if (ref.list !== 'dress' && ref.list !== 'covers') {
    return 'ground';
  }

  const dress = dressOf(road, ref);
  const place = { terrain: mission.terrain, zone: mission.zones[ref.zone], water };

  return standsOf.dress(dress, place, backdrop.tiles.dress[dress.name]);
}

const boxOf = ({ left, top, width, height }) => ({
  x: Math.round(left),
  y: Math.round(top),
  width: Math.round(width),
  height: Math.round(height),
});

// the map tour's editor finds each box from the game's own drawing code, so none is guessed here
export function thingData({ mission, view, backdrop }, water) {
  const spec = MISSION_SPECS[mission.index];
  const road = { mission, backdrop, spec, water };
  const decks = new Map(
    byZone(spec, 'platforms', mission.terrain.platforms).map(({ ref, laid }) => [
      `${ref.zone}/${ref.index}`,
      laid,
    ]),
  );

  const placed = sceneObjects({ spec, mission, view, picks: LISTS }).map(
    ({ key, ref, name, box, mask, layer }) => ({
      id: key,
      name,
      file: fileOf(mask?.image),
      ...boxOf(box),
      layer: layer === LAYERS.behind ? 'behind' : 'middle',
      stands: standsFor(road, ref, decks),
    }),
  );

  return [...placed, ...layerThings({ mission, backdrop })];
}
