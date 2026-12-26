import { BOAT_KINDS } from '../../../data/boats.js';
import { placeFloat } from '../flood/flood-floats.js';

// a thing is met this many rows over the line, clear of what only lies drowned under it
const OVER = 2;
// a pixel this opaque (its alpha) or more is part of a thing
const SOLID = 160;
// a gap or a thing narrower than this is not told apart
const LEAST = 3;
// to look along a picture holds the frame up by about a millisecond, so no more than so many are
// looked at in one for each water; till then the line runs on over the others
const LOOKS = 2;

const read = new WeakMap();

export function joined(spans) {
  const lines = [];
  for (const { from, to } of [...spans].sort((one, two) => one.from - two.from)) {
    const last = lines[lines.length - 1];
    if (last && from - last.to < LEAST) {
      last.to = Math.max(last.to, to);
    } else {
      lines.push({ from, to });
    }
  }

  return lines.filter(({ from, to }) => to - from >= LEAST);
}

function solidRuns(pixels, width) {
  const runs = [];
  for (let x = 0; x < width; x++) {
    if (pixels[x * 4 + 3] >= SOLID) {
      runs.push({ from: x, to: x + 1 });
    }
  }

  return joined(runs);
}

function lookThrough(createCanvas, image, row) {
  const { width } = image;
  const context = createCanvas(width, 1).getContext('2d', { willReadFrequently: true });
  if (!context.getImageData) {
    return [];
  }

  context.drawImage(image, 0, row, width, 1, 0, 0, width, 1);
  const pixels = context.getImageData(0, 0, width, 1)?.data;

  return pixels ? solidRuns(pixels, width) : [];
}

const lookerFor = (createCanvas) => ({ createCanvas, left: LOOKS, isDone: true });

// where a picture is solid along one of its rows; looked for once for each picture and row, as it
// never changes
export function solidAlong(looker, image, row) {
  if (row < 0 || row >= image.height) {
    return [];
  }

  const rows = read.get(image) ?? new Map();
  read.set(image, rows);
  if (!rows.has(row) && looker.left <= 0) {
    looker.isDone = false;

    return [];
  }

  if (!rows.has(row)) {
    looker.left -= 1;
    rows.set(row, lookThrough(looker.createCanvas, image, row));
  }

  return rows.get(row);
}

const shifted = (runs, by) => runs.map(({ from, to }) => ({ from: from + by, to: to + by }));

const pictured = (art) => (art.frames?.length ? art.frames[0] : art);

const reaches = (flood, from, width) => from < flood.to && from + width > flood.from;

// the stretches of ground whose pictures are laid whole, for the road as it is now
// (../../tiles/laid-stretches.js): one far off is let go, and one ahead is laid a step at a time
const groundsOf = ({ tiles, terrain }) =>
  [...(tiles.laid?.values() ?? [])].filter(
    ({ canvas, steps, terrain: laidOn }) =>
      canvas &&
      !steps &&
      laidOn.heights === terrain.heights &&
      laidOn.platforms === terrain.platforms,
  );

function groundIn(flood, { grounds, looker }, row) {
  const through = (image, top) => solidAlong(looker, image, row - OVER - top);

  return grounds
    .filter(({ stretch, canvas }) => reaches(flood, stretch.from, canvas.width))
    .flatMap(({ stretch, canvas, live }) => [
      ...shifted(through(canvas, 0), stretch.from),
      ...live
        .filter(({ art, behind }) => !behind && pictured(art).ready)
        .flatMap(({ art, left, top }) => shifted(through(pictured(art).image, top), left)),
    ]);
}

function decksIn(flood, { tiles, terrain, looker }, row) {
  return terrain.platforms
    .filter(({ x, width }) => reaches(flood, x, width))
    .map((deck) => ({ deck, art: tiles.decks?.[deck.art ?? deck.kind] }))
    .filter(({ art }) => art?.ready && !art.ride)
    .flatMap(({ deck, art }) => {
      const left = Math.round(deck.x + (deck.width - art.image.width) / 2);

      return shifted(solidAlong(looker, art.image, row - OVER - (deck.y - art.walk)), left);
    });
}

const stood = new WeakMap();

// the ground's things are asked for again only once more of the road is laid, or less, or a deck has gone
function thingsOn(flood, place, row) {
  const { terrain } = place;
  const grounds = groundsOf(place);
  const key = `${row}:${grounds.map(({ stretch }) => stretch.from)}`;
  const last = stood.get(flood);
  if (last?.key === key && last.platforms === terrain.platforms) {
    return last.things;
  }

  const { looker } = place;
  const ground = groundIn(flood, { grounds, looker }, row);
  const things = joined([...ground, ...decksIn(flood, place, row)]);
  if (looker.isDone) {
    stood.set(flood, { key, platforms: terrain.platforms, things });
  }

  return things;
}

function floating(flood, { tiles, looker, ...place }, row) {
  return flood.floats.flatMap((float) => {
    const art = tiles.dress?.[float.piece];
    const picture = art?.ready && pictured(art);
    const spot = picture?.ready && placeFloat(float, picture.image, place);

    return spot ? shifted(solidAlong(looker, picture.image, row - OVER - spot.top), spot.left) : [];
  });
}

const hulls = (boats = []) =>
  boats
    .filter(({ kind, state }) => BOAT_KINDS[kind] && state !== 'sinking')
    .map(({ kind, x }) => ({ from: Math.round(x), to: Math.round(x) + BOAT_KINDS[kind].width }));

const isMoving = ({ level, target = level }) => Math.round(level) !== Math.round(target);

// what stands or floats in a water across its line, left to right: walls, posts, jars, trees and
// hulls. A water on the rise is not looked along, row after row, until it has come to rest
export function thingsAcross(flood, { game, tiles, zone }, row) {
  const { terrain, tickCount: tick, boats } = game;
  const canLook = tiles?.createCanvas && !isMoving(flood);
  const place = { tiles, terrain, zone, tick, looker: lookerFor(tiles?.createCanvas) };
  const things = canLook ? [...thingsOn(flood, place, row), ...floating(flood, place, row)] : [];

  return joined([...things, ...(flood.lake ? hulls(boats) : [])]);
}

// a stretch of the line in turn over open water and across things (`meets`)
export function brokenLine({ from, to }, things) {
  const parts = [];
  let x = from;
  for (const thing of things) {
    const start = Math.max(x, thing.from);
    const end = Math.min(to, thing.to);
    if (end > start) {
      parts.push({ from: x, to: start, meets: false }, { from: start, to: end, meets: true });
      x = end;
    }
  }

  return [...parts, { from: x, to, meets: false }].filter((part) => part.to > part.from);
}
