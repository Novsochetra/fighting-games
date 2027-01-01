import { VIEW_HEIGHT } from '../../config.js';
import { BASIN } from '../basins.js';
import { FLOOD } from '../flood.js';
import { waterAt } from './moats.js';
import { groundAt } from './terrain.js';

// a dry basin with a gap in it, as a flood that has run out, lies under the screen
const OUT_OF_SIGHT = VIEW_HEIGHT + 12;

const within = ({ from, to }, x) => x >= from && x < to;

export const inBasin = (flood, x) => (flood.basins ?? []).some((basin) => within(basin, x));

function bedOf(terrain, { from, to }) {
  let bed = -Infinity;
  for (let x = from; x < to; x++) {
    bed = Math.max(bed, waterAt(terrain, x) ? OUT_OF_SIGHT : groundAt(terrain, x));
  }

  return Math.min(bed, OUT_OF_SIGHT);
}

function floorsAt(terrain, x) {
  const decks = terrain.platforms.filter((deck) => x >= deck.x && x <= deck.x + deck.width);

  return [...(waterAt(terrain, x) ? [] : [groundAt(terrain, x)]), ...decks.map(({ y }) => y)];
}

// the highest a basin may stand as the wave called at `at` is fought: the ankles over its floor,
// where the only floor there lies in the basin
function limitOf(terrain, span, { at, row }) {
  const floors = within(span, at) ? floorsAt(terrain, at) : [];
  const drowned = floors.length > 0 && floors.every((floor) => floor - row > FLOOD.ankle);

  return drowned ? Math.min(...floors) - FLOOD.ankle : -Infinity;
}

function levelsOf(terrain, basin, { waves, bed }) {
  const { levels } = basin;

  return Array.from({ length: waves.length + 1 }, (_, done) => {
    const row = Math.min(levels[Math.min(done, levels.length - 1)] ?? bed, bed);
    const wave = waves[done];

    return wave ? Math.max(row, limitOf(terrain, basin, { at: wave.at, row })) : row;
  });
}

// a basin may fill at a pace of its own, rows a tick
const lookOf = ({ look, glints, shade, pace, ...own }, flood) => ({
  look: look ?? flood.look,
  glints: glints === undefined ? flood.glints : glints,
  shade: shade ?? flood.shade,
  over: own.over ?? false,
  falls: own.falls ?? true,
  back: own.back ?? true,
  within: own.within ?? false,
  bank: own.bank ?? null,
  costs: own.costs,
  hidden: own.hidden,
  open: own.open,
  pace: pace ?? BASIN.pace,
});

// a basin that comes this near the end of its zone's own water ends where that does
const NEAR = 16;

function reaching(basin, water) {
  const from = water && Math.abs(basin.from - water.from) < NEAR ? water.from : basin.from;
  const to = water && Math.abs(basin.to - water.to) < NEAR ? water.to : basin.to;

  return { ...basin, from, to };
}

function basinOf(mission, zone, basin) {
  const { from, to } = basin;
  const { terrain, zones } = mission;
  const { waves, flood } = zone;
  const bed = basin.over ? OUT_OF_SIGHT : bedOf(terrain, basin);
  const levels = levelsOf(terrain, basin, { waves, bed });

  return {
    ...lookOf(basin, flood),
    basin: true,
    zone: zones.indexOf(zone),
    boss: Boolean(zone.boss),
    lake: false,
    from,
    to,
    joined: { before: false, after: false },
    bed,
    levels,
    done: 0,
    floors: waves.map(() => -Infinity),
    limits: levels.map(() => -Infinity),
    past: [],
    turned: null,
    places: waves.map(({ at }) => at),
    leave: zone.exit?.x ?? zone.right,
    floats: flood.floats.filter(({ x }) => within(basin, x)),
    rushes: flood.rushes,
    level: levels[0],
    target: levels[0],
    fought: 0,
    surge: null,
    stirs: [],
  };
}

export const isDry = ({ basin, level, bed }) => Boolean(basin) && level >= bed;

// a road's waters with its basins after them, so whoever asks for the water at a spot finds a
// basin's before its zone's (`floodAt`); what floats lies on the water it is in
export function withBasins(mission, floods) {
  const zones = mission.zones.filter(({ flood }) => flood?.basins);
  if (!zones.length) {
    return floods;
  }

  const basins = zones.flatMap((zone) =>
    zone.flood.basins.map((basin) => {
      const own = floods.find((flood) => mission.zones[flood.zone] === zone);

      return basinOf(mission, zone, reaching(basin, own));
    }),
  );

  const waters = floods.map((flood) => {
    const zone = mission.zones[flood.zone];

    return { ...flood, floats: flood.floats.filter(({ x }) => !inBasin(zone.flood, x)) };
  });

  return [...waters, ...basins];
}
