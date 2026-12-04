import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawLights } from '../scene/scene-lights.js';
import { sceneSpan } from '../scene/zone-scenes.js';
import { TILE } from './tile-cells.js';
import { dressLights, placeDress } from './tile-dress.js';
import { drawTileGround } from './tile-ground.js';
import { drawBack, drawMass } from './tile-masses.js';
import { drawDecks } from './tile-decks.js';
import { drawWaking } from './tile-live.js';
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

    return kit?.ready && inView ? [{ from, to, kit: kit.image, shading: kit.shading, zone }] : [];
  });
}

function tilePlatforms(terrain, { from, to }) {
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

// a hanger is never cut short: of its kind (`hang-root`, `hang-root-104`, …) the tallest that
// ends clear of what is under it hangs there, and if none fits, none does
function placeHanger(dress, { terrain, masses, pieces }) {
  const road = { terrain, masses };
  const placed = placeDress(dress, pieces[dress.name], road);
  if (!placed?.sways || placed.reach >= placed.art.image.height) {
    return placed;
  }

  const kind = dress.name.replace(/-\d+$/, '');
  const fitting = Object.entries(pieces)
    .filter(([name, art]) => name.replace(/-\d+$/, '') === kind && art.ready)
    .map(([, art]) => art)
    .filter((art) => art.image.height <= placed.reach)
    .sort((first, second) => second.image.height - first.image.height);

  return fitting.length ? placeDress(dress, fitting[0], road) : null;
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

const isLive = ({ art, sways }) => Boolean(art.awake || art.bolts || art.frames.length || sways);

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

// back walls and pieces set behind the ground first, then the ground, the blocks and ledges over
// it, and the dressing on them
function layStretch(context, { stretch, terrain, tiles, shade, pieces }) {
  const { from, to } = stretch;
  context.translate(-from, 0);

  const { kit, zone } = stretch;
  const shading = { ...stretch.shading, color: shade.color, rimColor: shade.rim };
  drawGapArt(context, { terrain, tiles, stretch });
  zone.tiles.backs.forEach((back) =>
    drawBack(context, kit, { back, textures: tiles.backs, shading }),
  );

  const lay = ({ art, left, top }) => context.drawImage(art.image, left, top);
  const still = pieces.placed.filter((piece) => !isLive(piece));
  still.filter((piece) => piece.behind).forEach(lay);

  const columns = { fromColumn: Math.floor(from / TILE), toColumn: Math.ceil(to / TILE) };
  drawTileGround(context, kit, { terrain, ...columns, shading });
  pieces.masses.forEach((mass) => drawMass(context, kit, mass));
  still.filter((piece) => !piece.behind).forEach(lay);

  return { lights: dressLights(still), waking: pieces.placed.filter(isLive) };
}

// the tiles of a stretch only change with the height table and its decks (a ledge that gives
// way leaves a new list of them), so they are laid once into a
// picture as wide as the stretch, and each frame shows the part of it in view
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
    const { canvas, height, lights, waking } = laid;
    const left = Math.max(stretch.from, cameraX);
    const width = Math.min(stretch.to, cameraX + VIEW_WIDTH) - left;
    const sourceX = left - stretch.from;

    painter.context.drawImage(canvas, sourceX, 0, width, height, left, 0, width, height);
    drawLights(painter.context, { halo: look.halo, lights, x: 0, tick: look.tick, flicker: FLAME });
    drawWaking(painter.context, { waking, look });
  }

  drawDecks(painter, { terrain, decks: tiles.decks, cameraX, fighters: look.fighters });
}
