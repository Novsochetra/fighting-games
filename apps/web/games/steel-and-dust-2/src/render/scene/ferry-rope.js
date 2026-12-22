import { LAKE_COLORS } from '../../art/lake-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { BOAT_KINDS, LAKE } from '../../data/boats.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { isConvoy } from '../../sim/hazards/boat-motion.js';
import { entriesOf, hangingRow, hangOf } from './ferry-rope-hang.js';
import { drawRopeRipples } from './ferry-rope-ripples.js';

const CREAK_TICKS = 11;
const WET_ROWS = 6;
const DRY = { light: LAKE_COLORS.ropeLight, body: LAKE_COLORS.rope };
const WET = { light: LAKE_COLORS.ropeWetLight, body: LAKE_COLORS.ropeWet };

const onPost = (thing, { ropeAt, left, top }) => ({
  x: Math.round(thing.x) - left + ropeAt[0],
  y: Math.round(thing.y) - top + ropeAt[1],
});

function landingPost(landing) {
  const { ropeAt, anchorX, anchorY } = LAKE_SPRITES[landing.kind];

  return ropeAt ? [onPost(landing, { ropeAt, left: anchorX, top: anchorY })] : [];
}

const isHauled = (ferry) => ferry.sailing && ferry.x < ferry.mooring;

// the stretches of the rope a ferry is hauled over on, from the near landing's post to the wheel on
// the ferry and from there to the far landing's; it trembles while she is hauled
function stretchesOf({ boats, landings, tick }) {
  const ferry = (boats ?? []).find((boat) => isConvoy(boat) && BOAT_KINDS[boat.kind].ropeAt);
  const ashore = (landings ?? []).flatMap(landingPost);
  if (!ferry || !ashore.length) {
    return [];
  }

  const { ropeAt, deckLeft, topY, rope } = BOAT_KINDS[ferry.kind];
  const wheel = onPost(ferry, { ropeAt, left: deckLeft, top: topY });
  const posts = [...ashore, wheel].sort((first, second) => first.x - second.x);
  const hauled = isHauled(ferry);
  const sway = hauled ? Math.sin(tick / CREAK_TICKS) * 0.8 : 0;

  return posts
    .slice(1)
    .map((to, i) => ({ hang: hangOf({ from: posts[i], to, rope, sway }), hauled, tick }));
}

// a column of it, its strands lit in turns; where it falls steeply it is as tall as it falls
function drawColumn(painter, { x, row, last }) {
  const top = Math.min(row, last < row ? last + 1 : row);
  const tones = row > LAKE.level - WET_ROWS ? WET : DRY;

  painter.use(LAKE_COLORS.ropeEdge).rect(x, row + 1, 1, 1);
  painter.use(x % 4 < 2 ? tones.light : tones.body).rect(x, top, 1, row - top + 1);
}

function drawStretch(painter, { hang, cameraX }) {
  const start = Math.max(hang.from.x, cameraX);
  const end = Math.min(hang.to.x, cameraX + VIEW_WIDTH);
  let last = hangingRow(hang, start);
  for (let x = start; x < end; x++) {
    const row = hangingRow(hang, x);
    if (row <= LAKE.level) {
      drawColumn(painter, { x, row, last });
    }

    last = row;
  }
}

export function drawFerryRope(painter, { cameraX, ...scene }) {
  for (const { hang } of stretchesOf(scene)) {
    drawStretch(painter, { hang, cameraX: Math.floor(cameraX) });
  }
}

export function drawFerryRipples(painter, { cameraX, ...scene }) {
  const onScreen = ({ x }) => x > cameraX - 30 && x < cameraX + VIEW_WIDTH + 30;
  for (const { hang, ...rest } of stretchesOf(scene)) {
    const entries = entriesOf(hang).filter(onScreen);
    drawRopeRipples(painter, { entries, rowAt: (x) => hangingRow(hang, x), ...rest });
  }
}
