import { VIEW_WIDTH } from '../../../config.js';
import { floorBelow } from '../../../sim/stage/terrain.js';
import { laidStones } from '../../tiles/laid-stretches.js';
import { deckSpot, decksInView } from '../../tiles/tile-decks.js';
import { flameOf, lightLamp } from './passed-lamps.js';

export const POOLS = { small: 24, middle: 38, large: 58 };
const FLICKER = 0.12;
const REACH = 1.8;
const SPREAD = 1.1;

// a piece of dressing with flames (`lit`) lights what is round it by itself, one pool for all its flames,
// `pool` its size (a candle's if it names none), `glow` its colour, `poolOnWall` where the wall it
// lights is a layer of the scene and not the road's own stone
function lampOfPiece({ art, left, top }) {
  if (!art.lit?.length) {
    return null;
  }

  return {
    ...flameOf({ art, left, top }),
    radius: POOLS[art.pool ?? 'small'],
    color: art.glow ?? 'lamp',
    passed: art.wakes === 'passed',
    wall: Boolean(art.poolOnWall),
  };
}

// a zone's list of lights may ask for one with no piece of its own: a fire that is painted, a doorway
const lampOfZone = ({ x, y, size = 'middle', wall = false }) => ({
  x,
  y,
  radius: POOLS[size],
  color: 'lamp',
  passed: false,
  wall,
});

const stoneUnder = (laid, { x }) => laid.find(({ from, to }) => x >= from && x < to) ?? null;

function floorUnder({ x, y, radius }, terrain) {
  const floor = floorBelow(terrain, Math.round(x), y + 1);
  const drop = floor - y;

  return drop > 0 && drop < radius * REACH ? { drop, radius: Math.round(radius * SPREAD) } : null;
}

function decksNear({ x }, { terrain, tiles }) {
  const near = decksInView({ terrain, decks: tiles.decks, cameraX: x - VIEW_WIDTH / 2 });

  return near.map(({ deck, art }) => ({
    picture: art.image,
    ...deckSpot(deck, { art, fighters: [] }),
  }));
}

function gather({ mission, terrain, tiles }, laid) {
  const pieces = laid.flatMap((stretch) => stretch.placed.map(lampOfPiece).filter(Boolean));
  const listed = mission.zones.flatMap((zone) =>
    (zone.lights ?? []).filter((light) => light.kind === 'pool').map(lampOfZone),
  );

  return [...pieces, ...listed].map((lamp) => ({
    ...lamp,
    stone: stoneUnder(laid, lamp),
    decks: decksNear(lamp, { terrain, tiles }),
    floor: floorUnder(lamp, terrain),
  }));
}

// every lamp of the road laid so far, gathered again only as another stretch of it is laid
export function lampsOn({ game, mission, backdrop }) {
  const { eclipse, tiles } = backdrop;
  const { terrain } = game;
  const laid = laidStones(tiles);
  const whichLaid = laid.map(({ from }) => from).join();

  const kept = eclipse.lamps;
  if (
    kept?.mission !== mission ||
    kept.platforms !== terrain.platforms ||
    kept.laid !== whichLaid
  ) {
    const list = gather({ mission, terrain, tiles }, laid);
    eclipse.lamps = { mission, platforms: terrain.platforms, laid: whichLaid, list };
  }

  return eclipse.lamps.list;
}

export function flicker(lamp, tick) {
  const swing = Math.sin(tick * 0.055 + lamp.x * 1.7) + 0.5 * Math.sin(tick * 0.131 + lamp.x);

  return 1 - FLICKER + (Math.round(swing * 2) / 3) * FLICKER;
}

export const lampStrength = (lamp, game) => flicker(lamp, game.tickCount) * lightLamp(lamp, game);
