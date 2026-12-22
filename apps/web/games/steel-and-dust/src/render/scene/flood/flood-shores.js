import { waterAt } from '../../../data/missions/moats.js';
import { groundAt } from '../../../data/missions/terrain.js';

// the road past its last zone
const PAST = 160;

const over = ({ from, to }, x) => x >= from && x < to;

function standingTop({ terrain, tiles, decks }, x, row) {
  const inWater = ({ top, bottom }) => top < row && bottom >= row;
  const hangs = tiles.hollows.some(
    (hollow) => over(hollow, x) && row > hollow.bottom && row <= hollow.floor,
  );
  const ground = hangs || waterAt(terrain, x) ? Infinity : groundAt(terrain, x);
  const masses = [...tiles.blocks, ...decks].filter((mass) => over(mass, x) && inWater(mass));
  const top = Math.min(ground, ...masses.map((mass) => mass.top));

  return top < row ? top : null;
}

function decksOf(terrain, { from, to }) {
  return terrain.platforms
    .filter(
      (deck) => deck.kind === 'tile' && !deck.bare && deck.x < to && deck.x + deck.width > from,
    )
    .map(({ x, y, width, depth = 16 }) => ({ from: x, to: x + width, top: y, bottom: y + depth }));
}

function scan(scene, { from, to, row }) {
  const walls = [];
  const edges = [];
  let last;
  for (let x = from; x < to; x++) {
    const top = standingTop(scene, x, row);
    if (last !== undefined && (top === null) !== (last === null)) {
      edges.push({ x, side: top === null ? 1 : -1 });
    }

    if (top !== null && top !== last) {
      walls.push({ from: x, to: x, top });
    }

    if (top !== null) {
      walls[walls.length - 1].to = x + 1;
    }

    last = top;
  }

  return { walls, edges };
}

const NO_TILES = { blocks: [], hollows: [] };
// what stands in a water only changes as its level or the road does, so it is looked for once
const known = new WeakMap();

function lookFor({ terrain, zone, flood }) {
  const row = Math.round(flood.level);
  const from = Math.max(0, Math.floor(flood.from));
  const span = { from, to: Math.min(zone.right + PAST, flood.to) };
  const scene = { terrain, tiles: zone.tiles ?? NO_TILES, decks: decksOf(terrain, span) };

  return { row, terrain, scene, ...scan(scene, { ...span, row }) };
}

function shoresOf(place) {
  const last = known.get(place.flood);
  if (last?.row === Math.round(place.flood.level) && last.terrain === place.terrain) {
    return last;
  }

  known.set(place.flood, lookFor(place));

  return known.get(place.flood);
}

// the walls standing in a zone's water along a run of it, each with its top; a step of a join is
// too short to hold more than one
export function wallsOn(run, { terrain, zone }) {
  const { scene, walls } = shoresOf({ terrain, zone, flood: run.flood });
  if (run.fall === 0) {
    return walls;
  }

  const top = standingTop(scene, (run.from + run.to) >> 1, run.row);

  return top === null ? [] : [{ from: run.from, to: run.to, top }];
}

export const edgesOn = (run, { terrain, zone }) =>
  run.fall === 0 ? shoresOf({ terrain, zone, flood: run.flood }).edges : [];
