import { VIEW_WIDTH } from '../../../config.js';
import { depthAt } from '../../../data/missions/floods.js';
import { heroesOf } from '../../../sim/coop/heroes.js';
import { isConvoy } from '../../../sim/hazards/boat-motion.js';
import { waterRowAt } from '../ambient/water-row.js';
import { asideAfter, isRidden, racing } from './raft-shoal.js';
import { clearFrame } from './clear-art.js';
import { keeping, LATEST, placesOf } from './shoal-places.js';

const TAU = Math.PI * 2;
// a shoal darts this far past its own places, so it is looked for as far off the screen
const ROOM = 90;
// a hero in the water is fled this far, this fast, and gone back from slowly
const SHY = { near: 58, dart: 2.6, calm: 0.9 };
// the fastest a shoal goes off from a raft that has landed
const PARTING = 1.3;
// a shoal that has not been looked at for so long starts again from its place
const GAP = 30;
// px a tick under which a fish is coming round
const TURNING = 0.06;
// the pictures of a fish by its pace: at ease, darting, and coming round
const EASY = { beats: [0, 1, 0, 2], ticks: 8 };
const FAST = { beats: [1, 2], ticks: 3 };
const TURN = { beats: [3], ticks: 1 };
const POSES = 4;

const swims = new WeakMap();

const placeAt = ({ x: [from, to], ticks = 520, start = 0 }, tick) =>
  (from + to) / 2 + ((to - from) / 2) * Math.sin(((tick + start) / ticks) * TAU);

const isWading = (game, { x, y, pool }) => Boolean(pool) || depthAt(game.terrain, x, y) > 0;

const waderBy = (game, x) =>
  [...heroesOf(game).filter(Boolean), ...(game.fighters ?? []).filter(({ pool }) => pool)]
    .filter((one) => Math.abs(one.x - x) < SHY.near && isWading(game, one))
    .sort((one, two) => Math.abs(one.x - x) - Math.abs(two.x - x))[0];

const toward = (from, to, most) => from + Math.max(-most, Math.min(most, to - from));

function moved(x, { game, shoal, left, tick, parted }) {
  const home = left + placeAt(shoal, tick) - asideAfter(parted);
  const wader = waderBy(game, x);
  if (!wader) {
    return toward(x, home, parted ? PARTING : SHY.calm);
  }

  const side = x < wader.x ? -1 : 1;
  const [from, to] = shoal.within ?? [shoal.x[0] - SHY.near, shoal.x[1] + SHY.near];
  const away = wader.x + side * (SHY.near + 12);

  return toward(x, Math.max(left + from, Math.min(left + to, away)), SHY.dart);
}

// a raft that lies at its mooring as it is first seen has been left long ago
const LONG_AGO = 600;

function firstSwim(shoal, { game, tick }) {
  const parted = shoal.aboard && isRidden(game) ? LONG_AGO : 0;
  const trail = Array.from(
    { length: LATEST + 2 },
    (_, i) => placeAt(shoal, tick - i) - asideAfter(parted),
  );

  return { trail, tick, parted };
}

// how far from `left` the middle of a shoal has been on each of the last ticks, the newest first
function trailOf(shoal, look) {
  const last = swims.get(shoal);
  const { tick } = look;
  if (!last || tick < last.tick || tick - last.tick > GAP) {
    swims.set(shoal, firstSwim(shoal, look));

    return swims.get(shoal).trail;
  }

  const { game, left } = look;
  for (; last.tick < tick; last.tick += 1) {
    last.parted = shoal.aboard && isRidden(game) ? last.parted + 1 : 0;
    const now = { game, shoal, left, tick: last.tick + 1, parted: last.parted };
    last.trail.unshift(moved(left + last.trail[0], now) - left);
    last.trail.pop();
  }

  return last.trail;
}

function beatOf(pace, tick) {
  const { beats, ticks } = (pace < TURNING && TURN) || (pace > 1 && FAST) || EASY;
  const step = Math.floor(tick / ticks) % beats.length;

  return beats[(step + beats.length) % beats.length];
}

function drawFish(context, art, { x, y, speed, tick, kind }) {
  const pace = Math.abs(speed);
  const picture = clearFrame(art, 'shoal-fish', { frame: kind * POSES + beatOf(pace, tick) });
  if (picture) {
    const image = speed < 0 ? picture.turned : picture.image;
    context.drawImage(image, Math.round(x) - (image.width >> 1), Math.round(y));
  }
}

function drawShoal(context, shoal, { game, art, base, tick }) {
  const trail = trailOf(shoal, { game, left: base, tick });
  const line = waterRowAt(game, base + trail[0]);
  const against = shoal.aboard ? racing(game) : 0;
  for (const place of placesOf(shoal)) {
    const { late, kind } = place;
    const own = keeping(place, tick);
    const y = shoal.y + own.y;
    if (line !== null && y > line + 1) {
      const speed = against + trail[late] - trail[late + 1];
      const x = base + trail[late] + own.x;
      drawFish(context, art, { x, y, speed, kind, tick: tick + place.behind * 3 });
    }
  }
}

export function drawShoals(context, shoals, { game, art, left, cameraX, tick }) {
  const raft = game.boats?.find(isConvoy);
  for (const shoal of shoals) {
    const base = shoal.aboard ? raft?.x : left;
    const [from, to] = shoal.x;
    const near = base + to > cameraX - ROOM && base + from < cameraX + VIEW_WIDTH + ROOM;
    if (base !== undefined && near) {
      drawShoal(context, shoal, { game, art, base, tick });
    }
  }
}

// what a shoal `shows` of itself over the water's tint, which eats up the fishes' dark backs
export function drawShoalsOver(context, shoals, look) {
  const whole = context.globalAlpha;
  for (const shoal of shoals.filter(({ shows }) => shows)) {
    context.globalAlpha = whole * shoal.shows;
    drawShoals(context, [shoal], look);
  }

  context.globalAlpha = whole;
}
