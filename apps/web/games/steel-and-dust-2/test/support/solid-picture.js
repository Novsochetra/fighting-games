import { EMPTY_TILE, tileAt } from '../../../../packages/map/src/tile-grid.js';
import { stripLayer } from '../../src/render/tiles/auto-grid.js';
import { tilePlatforms } from '../../src/render/tiles/stretch-pieces.js';
import { surfaceOf } from '../../src/render/tiles/tile-ground.js';
import { STEP_UP } from '../../src/sim/stage/terrain.js';

const TILE = 16;
const SCREEN = 216;
const HALF = 8;
// a hero's head stands under this, and at the top of a jump under this much more
const BODY = 32;
const JUMP = 56;
const ROAD = 300;

const middleOf = (column) => column * TILE + TILE / 2;
const isOver =
  (column) =>
  ({ from, to }) =>
    middleOf(column) >= from && middleOf(column) < to;

// what a strip-kit zone draws as stone is stone to its fighters, and the other way round: a list of
// the places of a zone where it is not, in words, each by its offsets from the zone's left wall
export function solidPictureProblems(mission, zone) {
  const scene = sceneOf(mission.terrain, zone);
  const found = [
    ['off the grid', offGrid],
    ['a hollow takes the walk line away', cutsTheRoad],
    ['a wall looks open', looksOpen],
    ['stone at body height', isAtBodyHeight],
    ['a head goes through a roof', isRoofToFallThrough],
    ['a ceiling lies under a deck jumped up to', isCeilingUnderADeck],
  ];

  return found.flatMap(([problem, isWrong]) =>
    spansOf(scene.columns.filter((column) => isWrong(scene, column))).map(
      ([from, to]) => `${problem}: ${from * TILE - zone.left} to ${to * TILE - zone.left}`,
    ),
  );
}

function sceneOf(terrain, zone) {
  const { blocks, hollows } = zone.tiles;
  const decks = tilePlatforms(terrain, { from: -Infinity, to: Infinity });
  const masses = [...blocks, ...decks];
  const layer = stripLayer(terrain, {
    fromColumn: Math.floor(Math.max(0, zone.left - ROAD) / TILE),
    toColumn: Math.ceil(zone.right / TILE),
    height: SCREEN,
    masses,
    hollows,
  });
  const columns = Array.from({ length: layer.columns - 2 }, (_, i) => layer.first + 1 + i);

  return { terrain, blocks, hollows, masses, layer, columns };
}

// columns side by side are one place
function spansOf(columns) {
  return columns.reduce((spans, column) => {
    const last = spans.at(-1);
    if (last?.[1] === column) {
      last[1]++;
    } else {
      spans.push([column, column + 1]);
    }

    return spans;
  }, []);
}

function offGrid({ blocks, hollows }, column) {
  const rowsOf = [
    ...blocks.map(({ top, bottom, ...span }) => ({ ...span, rows: [top, bottom] })),
    ...hollows.map(({ bottom, floor, ...span }) => ({ ...span, rows: [bottom, floor] })),
  ];

  return rowsOf
    .filter(isOver(column))
    .some(({ from, to, rows }) => from % TILE || to % TILE || rows.some((y) => y % HALF));
}

// a hollow right up to the walk line takes the ground's picture away whole, for a stage painted on
// its own; one a little under it would leave a rag of ground, and one over it is a mistake
function cutsTheRoad({ terrain, hollows }, column) {
  const surface = surfaceOf(terrain, column);
  const left = (hollows.find(isOver(column))?.bottom ?? Infinity) - surface;

  return Number.isFinite(surface) && (left < 0 || (left > 0 && left < HALF));
}

const isDrawn = ({ layer }, column, y) =>
  (tileAt(layer, column - layer.first, Math.floor(y / HALF)) ?? EMPTY_TILE) !== EMPTY_TILE;

// a rise whose own picture is taken away whole has one of the dressing in its place
const isPaintedApart = ({ terrain, hollows }, column) =>
  hollows.find(isOver(column))?.bottom === surfaceOf(terrain, column);

// boards laid a little over a floor are what is walked on there
function feetAt({ terrain }, column) {
  const x = middleOf(column);
  const floor = surfaceOf(terrain, column);
  const boards = terrain.platforms.filter(
    (deck) => deck.tread && x >= deck.x && x < deck.x + deck.width && floor - deck.y < HALF,
  );

  return Math.min(floor, ...boards.map((deck) => deck.y));
}

// a face too tall to walk up is drawn whole, from the feet of whoever stands before it to his head
function looksOpen(scene, column) {
  if (isPaintedApart(scene, column)) {
    return false;
  }

  const wall = surfaceOf(scene.terrain, column);

  return [-1, 1].some((side) => {
    const feet = feetAt(scene, column + side);
    if (!Number.isFinite(feet) || feet - wall <= STEP_UP) {
      return false;
    }

    const top = Math.max(wall, feet - BODY);
    const rows = Array.from({ length: Math.floor((feet - top) / HALF) }, (_, i) => top + i * HALF);

    // the bed of deep water lies under the screen, and nothing is drawn there
    return !rows.filter((y) => y < SCREEN).every((y) => isDrawn(scene, column, y));
  });
}

function floorsAt({ terrain }, column) {
  const x = middleOf(column);
  const decks = terrain.platforms.filter((deck) => x >= deck.x && x < deck.x + deck.width);

  return [surfaceOf(terrain, column), ...decks.map((deck) => deck.y)].filter(Number.isFinite);
}

// nobody walks through stone: what hangs over a floor is clear of a body's height
function isAtBodyHeight(scene, column) {
  const over = scene.masses.filter(isOver(column));

  return floorsAt(scene, column).some((floor) =>
    over.some(({ top, bottom }) => top < floor && bottom > floor - BODY),
  );
}

const isWalked = (scene, { top }, column) => floorsAt(scene, column).includes(top);

// a block a jump reaches is a ceiling (`solid`) or has a deck on it to come up through
function isRoofToFallThrough(scene, column) {
  const floors = floorsAt(scene, column);
  const isReached = ({ bottom }) =>
    floors.some((floor) => floor > bottom && floor - BODY - JUMP < bottom);

  return scene.blocks
    .filter(isOver(column))
    .some((block) => !block.solid && isReached(block) && !isWalked(scene, block, column));
}

// raiders under a deck leap up to it, and a ceiling between stops them
function isCeilingUnderADeck(scene, column) {
  return scene.blocks
    .filter(isOver(column))
    .some((block) => block.solid && isWalked(scene, block, column));
}
