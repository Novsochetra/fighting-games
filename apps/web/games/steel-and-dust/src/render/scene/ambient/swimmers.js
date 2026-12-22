import { VIEW_WIDTH } from '../../../config.js';
import { drawOnTheWing, sinceFlushed } from './flushed.js';
import { drawFx } from './fx-sprite.js';
import { shareShown } from './loops.js';
import { playingFrame } from './playing-frame.js';
import { drawSwimmerWake } from './swimmer-wake.js';
import { followerOf, swimAt } from './swim-path.js';
import { waterRowAt } from './water-row.js';

// the water a swimmer lies on: the road's own where there is some (a flood's sheet lies before the
// road, so it swims past the piers as well as under the arches), or its `row`, as on a far layer
export function swimRow({ parallax = 1, row = null }, { game, worldX }) {
  return parallax === 1 ? (waterRowAt(game, worldX) ?? row) : row;
}

// how far down the screen from the water's line it swims, nearer the viewer: always so many rows
// (`nearer`), or, as a flood climbs over the row it had (`rides`: that row and a share), all but its
// share of the climb, so it is lifted a little and never swept up among the fighters' feet
function nearerBy({ nearer = 0, rides }, line) {
  if (!rides) {
    return nearer;
  }

  const [from, share] = rides;

  return nearer + Math.round(Math.max(0, from - line) * (1 - share));
}

function bobOf({ bob = 0, bobPeriod = 90 }, at) {
  return Math.round(bob * Math.sin(((at.tick + at.x * 2) / bobPeriod) * Math.PI * 2));
}

// only what is over the water shows: as it bobs down, more of it goes under
function drawBody(painter, { swimmer, name, at, screenX, row }, sprites) {
  const { image } = sprites[name];
  const under = Math.max(0, (swimmer.sink ?? 0) + bobOf(swimmer, at));
  const shown = Math.max(0, image.height - under) / image.height;
  const isTurned = at.direction < 0 !== (swimmer.faces === 'left');

  drawFx(painter, sprites, name, {
    x: screenX - (image.width >> 1),
    y: row - image.height + under,
    alpha: (swimmer.alpha ?? 1) * at.shown,
    blend: swimmer.blend ?? 'source-over',
    flip: isTurned,
    shown,
  });
}

// where a swimmer shows on this tick, or null while it is away or off the screen
function placeOf(swimmer, image, { tick, cameraX, game, zoneLeft = 0 }) {
  const at = swimAt(swimmer, tick);
  const screenX = at && Math.round(at.x - cameraX * (swimmer.parallax ?? 1));
  if (!at || screenX + image.width < 0 || screenX - image.width > VIEW_WIDTH) {
    return null;
  }

  const row = swimRow(swimmer, { game, worldX: zoneLeft + at.x });

  // some are only there while the water lies low, or high (`shows`, as a loop's)
  const shown = row === null ? 0 : at.shown * shareShown(swimmer, row);

  return shown > 0
    ? { at: { ...at, tick, shown }, screenX, row: row + nearerBy(swimmer, row) }
    : null;
}

function drawSwimmer(painter, swimmer, air) {
  const name = playingFrame(swimmer, air.tick);
  const piece = air.sprites?.[name];
  const place = piece?.ready ? placeOf(swimmer, piece.image, air) : null;
  if (!place) {
    return;
  }

  // a bird leaves the water as a giant comes up out of it (`flies`)
  const since = swimmer.flies ? sinceFlushed(air.game?.boss) : null;
  if (since === null) {
    drawAfloat(painter, { swimmer, name, piece, place }, air);
  } else {
    drawOnTheWing(painter, { swimmer, since, place }, air);
  }
}

function drawAfloat(painter, { swimmer, name, piece, place }, air) {
  const { part } = air.effect;
  if (part !== 'wake') {
    drawBody(painter, { swimmer, name, ...place }, air.sprites);
  }

  if (swimmer.wake && part !== 'body') {
    const body = { half: piece.image.width >> 1, reach: swimmer.wake, tick: air.tick };
    const wake = { ...body, ...place, spreads: part === 'wake' };
    drawSwimmerWake(painter, wake, air.colors.glints[1]);
  }
}

const broodOf = (leader) => [
  leader,
  ...(leader.followers ?? []).map((follower) => followerOf(leader, follower)),
];

// what swims or drifts on the water, over the road's flood wherever it stands: a duck and the
// ducklings after her (`followers`, each `behind` her by so many px), a buffalo, a leaf. The flood's
// sheet covers what lies on the road's plane, so there the same swimmers are given twice: their
// bodies (`part: 'body'`) on the road and their wakes (`part: 'wake'`) in front
export function drawSwimmers(painter, air) {
  for (const swimmer of air.effect.swimmers.flatMap(broodOf)) {
    drawSwimmer(painter, swimmer, air);
  }

  painter.alpha(1);
}
