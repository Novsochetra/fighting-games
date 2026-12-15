import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawLights } from '../scene/scene-lights.js';
import { sceneSpan } from '../scene/zone-scenes.js';
import { TILE } from './tile-cells.js';
import { dressLights, placeHanger } from './tile-dress.js';
import { layGround } from './lay-ground.js';
import { drawBack } from './tile-masses.js';
import { drawDecks } from './tile-decks.js';
import { drawLive } from './tile-live.js';
import { groundAt } from '../../sim/stage/terrain.js';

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
    const kit = zone.tiles && tiles.kits[zone.tiles.kit];
    const { from, to } = tileSpan(mission, index);
    const inView = to > cameraX && from < cameraX + VIEW_WIDTH;

    return kit?.ready && inView ? stretchesOf(kit, { from, to, zone }) : [];
  });
}

// a block tile that failed to load leaves the kit's own cells to lay the ground, and a cap that
// failed leaves the wall's own tile on top
function stretchesOf(kit, { from, to, zone }) {
  if ([kit.block, kit.cap].some((picture) => picture && !picture.settled)) {
    return [];
  }

  const block = kit.block?.ready ? kit.block.image : null;
  const cap = block && kit.cap?.ready ? kit.cap.image : null;

  return [{ from, to, kit: kit.image, block, cap, shading: kit.shading, zone }];
}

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

function placedDressOf(stretch, { terrain, tiles, masses }) {
  return stretch.zone.tiles.dress
    .filter((dress) => tiles.dress[dress.name]?.ready)
    .map((dress) => placeHanger(dress, { terrain, masses, pieces: tiles.dress }))
    .filter(Boolean);
}

// a gap open to the air may show its own picture of what is far below (a moat's `art`), its top on
// the bank, cut to the gap
function drawGapArt(context, { terrain, tiles, stretch }) {
  for (const gap of terrain.water ?? []) {
    const art = gap.art && tiles.dress[gap.art];
    if (art?.ready && gap.to > stretch.from && gap.from < stretch.to) {
      context.save();
      context.beginPath();
      context.rect(gap.from, 0, gap.to - gap.from, VIEW_HEIGHT);
      context.clip();

      context.drawImage(art.image, gap.from, groundAt(terrain, gap.from - 1));
      context.restore();
    }
  }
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

  return { masses, placed: placedDressOf(stretch, { terrain, tiles, masses }) };
}

// the picture runs on below the screen as far as its dressing hangs (a skirt under a zone a ride
// reaches shows on the ride, below where the zone's screen ends)
function heightOf({ placed }) {
  const bottoms = placed
    .filter((piece) => !isLive(piece))
    .map(({ art, top }) => top + art.image.height);

  return Math.max(VIEW_HEIGHT, ...bottoms);
}

// a kit of its own material darkens toward its own shade (its `shade`, named in the road's
// `kitShades`), not the road's
export function stretchShading(shading, shade) {
  const color = shade.kits?.[shading?.shade] ?? shade.color;

  return { ...shading, color, rimColor: shade.rim };
}

// back walls and pieces set behind the ground first, then the ground, the blocks and ledges over
// it, and the dressing on them
function layStretch(context, { stretch, terrain, tiles, shade, pieces }) {
  context.translate(-stretch.from, 0);

  const { kit, zone } = stretch;
  const shading = stretchShading(stretch.shading, shade);
  drawGapArt(context, { terrain, tiles, stretch });
  zone.tiles.backs.forEach((back) =>
    drawBack(context, kit, { back, textures: tiles.backs, shading }),
  );

  const lay = ({ art, left, top }) => context.drawImage(art.image, left, top);
  const still = pieces.placed.filter((piece) => !isLive(piece));
  still.filter((piece) => piece.behind).forEach(lay);

  layGround(context, { stretch, terrain, masses: pieces.masses, shading });
  still.filter((piece) => !piece.behind).forEach(lay);

  return { lights: dressLights(still), live: pieces.placed.filter(isLive) };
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
    const height = heightOf(pieces);
    const canvas = tiles.createCanvas(stretch.to - stretch.from, height);
    const context = canvas.getContext('2d');
    context.imageSmoothingEnabled = false;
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
    drawLights(painter.context, { halo: look.halo, lights, x: 0, tick: look.tick, flicker: FLAME });
    drawLive(painter.context, { live, look });
  }

  drawDecks(painter, { terrain, decks: tiles.decks, cameraX, fighters: look.fighters });
}
