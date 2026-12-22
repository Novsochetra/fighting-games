import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawLights } from '../scene/scene-lights.js';
import { sceneSpan } from '../scene/zone-scenes.js';
import { drawStretchGround, loadedStretch } from './stretch-ground.js';
import { stretchShading } from './stretch-shading.js';
import { stripLooks } from './strip-looks.js';
import { roadMaterials } from './strip-neighbours.js';
import { drawStripStretch } from './strip-stretch.js';
import { TILE } from './tile-cells.js';
import { dressLights, placeHanger } from './tile-dress.js';
import { drawDecks } from './tile-decks.js';
import { drawLive } from './tile-live.js';
import { layBehind, layPieces } from './stretch-behind.js';
import { stretchCanvas } from './stretch-canvas.js';
import { drawWallHoles } from './wall-holes.js';

// a zone's tiled ground runs from the middle of the road before it to the middle of the road
// after, as its scenes do; a road a ride carries the heroes over belongs wholly to the zone the
// ride reaches, the pit or shaft its camera may show
function tileSpan(mission, index) {
  const { zones } = mission;
  const span = sceneSpan(mission, index);
  const from = zones[index - 1]?.exit ? zones[index - 1].right : span.from;
  const to = zones[index].exit && zones[index + 1] ? zones[index].right : span.to;

  return { from: Math.round(from), to: Math.round(to) };
}

// a lamp among the dressing flickers a good deal, as a flame in a niche does
const FLAME = 0.4;

export function tileStretches(mission, tiles, cameraX) {
  if (!tiles) {
    return [];
  }

  return mission.zones.flatMap((zone, index) => {
    const span = tileSpan(mission, index);
    const inView = span.to > cameraX && span.from < cameraX + VIEW_WIDTH;
    const materials = roadMaterials(mission, index, { span, kits: tiles.kits });
    const stretch = inView && loadedStretch(tiles, zone, { ...span, materials });

    return stretch ? [stretch] : [];
  });
}

export { stretchShading };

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
function piecesOf(stretch, { terrain, tiles }) {
  const standing = stretch.zone.tiles.blocks.filter(
    (block) =>
      !(terrain.gone ?? []).some((gone) => gone.from === block.from && gone.top === block.top),
  );
  const masses = [...standing, ...tilePlatforms(terrain, stretch)];
  const undersides = undersidesOf(stretch.zone, masses);

  return { masses, placed: placedDressOf(stretch, { terrain, tiles, undersides }) };
}

// an autotiled stretch carries its ground two screens on, so a ride never brings it in as a slab
// with sky under it
const CARRIED = VIEW_HEIGHT * 3;

// the picture runs on below the screen as far as its dressing hangs (a skirt under a zone a ride
// reaches shows on the ride, below where the zone's screen ends)
function heightOf(stretch, { placed }) {
  const bottoms = placed
    .filter((piece) => !isLive(piece))
    .map(({ art, top }) => top + art.image.height);

  return Math.max(stretch.atlases ? CARRIED : VIEW_HEIGHT, ...bottoms);
}

function layStretch(context, { stretch, terrain, tiles, shade, pieces }) {
  const shading = stretchShading(stretch.shading, shade);
  const still = pieces.placed.filter((piece) => !isLive(piece));
  const looks = stretch.shading?.strip ? stripLooks(stretch.worn, shade) : null;
  const { masses } = pieces;
  const behind = { stretch, terrain, tiles, shading, looks, masses, still };
  layBehind(context, behind);

  const ground = { stretch, terrain, masses, shading, height: heightOf(stretch, pieces) };
  if (looks) {
    drawStripStretch(context, { ...ground, looks, tiles });
  } else {
    drawStretchGround(context, ground);
  }

  layPieces(
    context,
    still.filter((piece) => !piece.behind),
  );

  return { behind, lights: dressLights(still), live: pieces.placed.filter(isLive) };
}

// the tiles of a stretch only change with the height table and its decks (a ledge that gives way
// leaves a new list of them), so they are laid once into a picture as wide as the stretch, and
// each frame shows the part of it in view
function laidStretch(tiles, terrain, { stretch, shade }) {
  let byHeights = tiles.laid.get(terrain.heights);
  if (!byHeights) {
    byHeights = new WeakMap();
    tiles.laid.set(terrain.heights, byHeights);
  }

  let byStretch = byHeights.get(terrain.platforms);
  if (!byStretch) {
    byStretch = new Map();
    byHeights.set(terrain.platforms, byStretch);
  }

  if (!byStretch.has(stretch.from)) {
    const pieces = piecesOf(stretch, { terrain, tiles });
    const height = heightOf(stretch, pieces);
    const { canvas, context } = stretchCanvas(tiles, stretch, height);
    byStretch.set(stretch.from, {
      canvas,
      height,
      ...layStretch(context, { stretch, terrain, tiles, shade, pieces }),
    });
  }

  return byStretch.get(stretch.from);
}

export function drawTileStretches(painter, { stretches, terrain, tiles, cameraX, look }) {
  if (!tiles) {
    return;
  }

  for (const stretch of stretches) {
    const laid = laidStretch(tiles, terrain, { stretch, shade: look.shade });
    const { canvas, height, lights, live } = laid;
    const left = Math.max(stretch.from, cameraX);
    const width = Math.min(stretch.to, cameraX + VIEW_WIDTH) - left;
    const sourceX = left - stretch.from;

    painter.context.drawImage(canvas, sourceX, 0, width, height, left, 0, width, height);
    drawWallHoles(painter.context, { holes: look.holes, stretch, tiles, laid });
    drawLights(painter.context, { halo: look.halo, lights, x: 0, tick: look.tick, flicker: FLAME });
    drawLive(painter.context, { live, look });
  }

  drawDecks(painter, { terrain, decks: tiles.decks, cameraX, fighters: look.fighters });
}
