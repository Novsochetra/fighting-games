import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../config.js';
import { RING_TICKS } from '../../sim/hazards/wading.js';
import { missionOf } from '../../sim/stage/mission.js';
import { drawFx } from './ambient/fx-sprite.js';

const HALF = 8;
const VEIL = 0.42;
const RING_REACH = 15;
// the road's own pictures of them, by the water's name (`ring-flood-0`): so many frames each
const RING_FRAMES = 6;
const SPLASH = { name: 'splash-large', frames: 9, ticks: 34 };

const onScreen = (x, cameraX) => x > cameraX - 30 && x < cameraX + VIEW_WIDTH + 30;

// the near half of the water, over the feet of whoever stands in it and all along, so it shows no edge
// round any of them
function drawVeil(painter, { from, to, level, foot }, { body, veil = VEIL }) {
  painter.use(body).alpha(veil);
  painter.rect(from, level + 1, to - from, foot - level - 1);
}

// the pale line round his legs, broken in front of him where he pushes through it
function drawCollar(painter, fighter, { color, tick }) {
  const { x, facing, scale, wading, state } = fighter;
  const half = Math.round(HALF * scale);
  const lap = (Math.floor(tick / 9) + Math.round(x / 7)) % 3;
  const isMoving = state === 'walk' || state === 'run' || state === 'dash';

  painter.use(color).alpha(0.75);
  painter.rect(x - half + lap, wading.level, half - lap - 1, 1);
  painter.rect(x + 1, wading.level, half - 2 + lap, 1);
  if (isMoving) {
    const bow = facing > 0 ? x + half + 1 : x - half - 5;
    painter.alpha(0.55).rect(bow, wading.level - 1, 4, 1);
  }
}

const pictureName = (name, water, frame) => `${[name, water].filter(Boolean).join('-')}-${frame}`;

// every picture that waded water of this name asks its backdrop's `fx` for
export const picturesOfWater = (water) =>
  [{ name: 'ring', frames: RING_FRAMES }, SPLASH].flatMap(({ name, frames }) =>
    Array.from({ length: frames }, (_, frame) => pictureName(name, water, frame)),
  );

// a ring seen from the side: two dashes that run apart, shorter and fainter
export function ringDashes({ x, y, size, time }) {
  const share = time / RING_TICKS;
  const reach = Math.round(4 + RING_REACH * size * Math.sqrt(share));
  const width = Math.max(1, Math.round(5 * (1 - share)));

  return [-1, 1].map((side) => ({
    x: side < 0 ? x - reach - width : x + reach,
    y: y + 1 + Math.round(share * 2),
    width,
    alpha: 0.7 * (1 - share),
  }));
}

// a picture of the water's own over a ring; false while it is not in
function drawPicture(painter, sprites, { name, share, frames, ring, up }) {
  const file = pictureName(name, ring.water, Math.floor(share * frames));
  const { width = 0, height = 0 } = sprites?.[file]?.image ?? {};
  const box = { x: Math.round(ring.x) - (width >> 1), y: ring.y + 2 - Math.round(height * up) };

  return drawFx(painter, sprites, file, { ...box, blend: 'source-over' });
}

function drawRing(painter, ring, { colors, sprites }) {
  if (ring.size > 1 && ring.time < SPLASH.ticks) {
    drawPicture(painter, sprites, { ...SPLASH, share: ring.time / SPLASH.ticks, ring, up: 1 });
  }

  const spread = { name: 'ring', frames: RING_FRAMES, share: ring.time / RING_TICKS, up: 0.5 };
  if (drawPicture(painter, sprites, { ...spread, ring })) {
    return;
  }

  painter.use(colors.line);
  for (const { x, y, width, alpha } of ringDashes(ring)) {
    painter.alpha(alpha).rect(x, y, width, 1);
  }
}

const colorsOf = (look, { water }) => look[water] ?? look.pool;

function drawVeils(painter, spans, { look, cameraX }) {
  for (const span of spans.filter(({ from, to }) => to > cameraX && from < cameraX + VIEW_WIDTH)) {
    drawVeil(painter, span, colorsOf(look, span));
  }
}

// waded water lies over the feet of whoever stands in it, and the rings of his steps run out on it;
// drawn over the fighters, in the colours of the road's pools or its own
export function drawWadeWater(painter, { game, backdrop, cameraX }) {
  const look = PAINTED_THEMES[missionOf(game).theme];
  if (!game.wading?.spans.length || !look?.pool) {
    return;
  }

  const { spans, rings } = game.wading;
  const sprites = backdrop?.zoneScenes?.fx;
  const inSight = ({ x }) => onScreen(x, cameraX);

  drawVeils(painter, spans, { look, cameraX });
  for (const ring of rings.filter(inSight)) {
    drawRing(painter, ring, { colors: colorsOf(look, ring), sprites });
  }

  for (const fighter of game.fighters.filter((each) => each.wading && inSight(each))) {
    const color = colorsOf(look, fighter.wading).line;
    drawCollar(painter, { ...fighter, x: Math.round(fighter.x) }, { color, tick: game.tickCount });
  }

  painter.alpha(1);
}
