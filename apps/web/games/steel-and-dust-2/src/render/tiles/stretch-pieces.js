import { VIEW_HEIGHT } from '../../config.js';
import { TILE } from './tile-cells.js';
import { placeHanger } from './tile-dress.js';
import { drawnMasses } from './tile-masses.js';

export function tilePlatforms(terrain, { from, to }) {
  return terrain.platforms
    .filter(
      (deck) => deck.kind === 'tile' && !deck.bare && deck.x < to && deck.x + deck.width > from,
    )
    .map(({ x, y, width, depth = TILE }) => ({
      from: x,
      to: x + width,
      top: y,
      bottom: y + depth,
    }));
}

export const undersidesOf = (zone, masses) => [...masses, ...(zone.tiles.hollows ?? [])];

function placedDressOf(stretch, { terrain, tiles, undersides: masses }) {
  return stretch.zone.tiles.dress
    .filter((dress) => tiles.dress[dress.name]?.ready)
    .map((dress) => placeHanger(dress, { terrain, masses, pieces: tiles.dress }))
    .filter(Boolean);
}

// a still piece that stands in front of a live one (a cart before its grazing oxen) is drawn live
// too (`live`), after it, instead of being laid into the stretch's picture under it
export const isLive = ({ art, sways }) =>
  Boolean(art.awake || art.bolts || art.frames.length || art.live || sways);

// the blocks and decks of a stretch, and its dressing on them; a block that gave way (`gone` on
// the run's terrain) is laid no more
export function piecesOf(stretch, { terrain, tiles }) {
  const standing = stretch.zone.tiles.blocks.filter(
    (block) =>
      !(terrain.gone ?? []).some((gone) => gone.from === block.from && gone.top === block.top),
  );
  const masses = [...standing, ...tilePlatforms(terrain, stretch)];
  const undersides = undersidesOf(stretch.zone, masses);
  const placed = placedDressOf(stretch, { terrain, tiles, undersides });

  return { masses: drawnMasses(masses), placed };
}

// two runs over the same road lay the same pieces, though each has a list of decks of its own
export const piecesKey = ({ masses, placed }) =>
  JSON.stringify([
    masses.map(({ from, to, top, bottom }) => [from, to, top, bottom]),
    placed.map(({ art, left, top, behind }) => [art.dressName, left, top, behind]),
  ]);

// an autotiled stretch carries its ground two screens on, so a ride never brings it in as a slab
// with sky under it
const CARRIED = VIEW_HEIGHT * 3;

// the picture runs on below the screen as far as its dressing hangs (a skirt under a zone a ride
// reaches shows on the ride, below where the zone's screen ends)
export function heightOf(stretch, { placed }) {
  const bottoms = placed
    .filter((piece) => !isLive(piece))
    .map(({ art, top }) => top + art.image.height);

  return Math.max(stretch.atlases ? CARRIED : VIEW_HEIGHT, ...bottoms);
}
