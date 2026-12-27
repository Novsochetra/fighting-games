import { VIEW_WIDTH } from '../../config.js';
import { placeDress } from '../tiles/tile-dress.js';

const HALF = 10;
const MARGIN = 60;
// lower than this a thing lies flat and dust may run over it; broader, it is a wall and has dust at its foot
const FLAT = 9;
const BROAD = 44;

const inView = ({ x }, cameraX) => x > cameraX - MARGIN && x < cameraX + VIEW_WIDTH + MARGIN;

function standOf(dress, { terrain, tiles }) {
  const art = tiles.dress[dress.name];
  const { width, height } = art?.image ?? {};
  if (!art?.ready || art.wind || height < FLAT || width > BROAD) {
    return [];
  }

  const { left, top } = placeDress(dress, art, { terrain });

  return [{ from: left, to: left + width, foot: top + height }];
}

// what stands on the road in view and how low its foot is: jars and crates, candles, posts, stones. Dust that runs
// along the ground goes by behind them
export function roadStands({ game, mission, tiles, cameraX }) {
  const { terrain } = game;
  const loose = [...(game.breakables ?? []), ...(game.crates ?? [])]
    .filter((thing) => inView(thing, cameraX))
    .map(({ x, y }) => ({ from: x - HALF, to: x + HALF, foot: y }));
  const dress = (tiles ? mission.zones : [])
    .flatMap((zone) => zone.tiles?.dress ?? [])
    .filter((piece) => piece.on === 'ground' && inView(piece, cameraX));

  return [...loose, ...dress.flatMap((piece) => standOf(piece, { terrain, tiles }))];
}
