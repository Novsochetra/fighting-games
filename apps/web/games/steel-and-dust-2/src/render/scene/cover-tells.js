import { FX_COLORS } from '../../art/fx-colors.js';
import { HIDE } from '../../data/ambush.js';
import { heroesOf, inFight } from '../../sim/coop/heroes.js';
import { drawFlight } from './cover-flight.js';
import { flushPlace, tellUnder } from './cover-flush.js';
import { drawPeek } from './cover-peek.js';

// a tell's frames step every `twitch` ticks; frame 0 is it at rest, the rest its twitch, played
// from the start of every period. What the raider leaves the cover with plays its frames once,
// every `flushTicks`, on the way cover-flush.js gives it (a bird taking off)
const TWITCH = 6;
const FLUSH_TICKS = 8;
const GLINT_TICKS = 4;
// the tell peeks over the cover's top by all but this many rows of it, or as many as it says (`sink`)
const SINK = 3;
const DROP_TICKS = 30;

function picturesOf(tiles, name) {
  const piece = name && tiles?.dress[name];
  if (!piece) {
    return [];
  }

  return piece.frames.length ? piece.frames : [piece];
}

function drawPicture(context, picture, { x, bottom }) {
  if (picture?.ready) {
    context.drawImage(
      picture.image,
      Math.round(x - picture.image.width / 2),
      bottom - picture.image.height,
    );
  }
}

// as he gathers himself to leap the tell shakes through its twitch over and over
function tellFrame(frames, { tick, tell, seed, ready }) {
  if (ready > 0 && frames.length > 1) {
    return frames[1 + (Math.floor(ready / 2) % (frames.length - 1))];
  }

  const phase = (tick + seed) % Math.max(tell?.period ?? 120, 1);
  const index = Math.floor(phase / (tell?.twitch ?? TWITCH));

  return frames[index < frames.length ? index : 0];
}

// where on the cover's top the tell sits: its middle, or as far off it as the cover says (`tuft`)
function tellSpot(cover) {
  const [dx, dy] = cover.tuft ?? [0, 0];

  return { x: Math.round(cover.x + dx), top: Math.round(cover.y - cover.height + dy) };
}

function drawGlints(painter, { cover, spot, tick, heroes }) {
  const range = cover.hider.tell?.glintRange ?? HIDE.glintRange;
  const near = (hero) => inFight(hero) && Math.abs(hero.x - cover.x) <= range;
  const blinking = (tick + Math.round(cover.x)) % HIDE.glintEvery < GLINT_TICKS;
  if (!blinking || !heroes.some(near)) {
    return;
  }

  painter.use(FX_COLORS.coverGlint).rect(spot.x - 3, spot.top + 2, 1, 1);
  painter.rect(spot.x + 2, spot.top + 2, 1, 1);
}

// a tell that sheds (`drops`: a dry leaf cape) lets two leaves fall from it at each twitch
function drawDrops(painter, { tell, spot, tick, seed }) {
  const age = (tick + seed) % Math.max(tell.period ?? 120, 1);
  if (!tell.drops || age >= DROP_TICKS) {
    return;
  }

  painter.use(FX_COLORS.coverLeaf);
  for (const side of [-1, 1]) {
    const x = spot.x + side * 4 + Math.round(Math.sin(age / 4 + side) * 2);
    painter.rect(x, spot.top + Math.round(age * (side > 0 ? 0.7 : 0.5)), 2, 1);
  }
}

function drawHiding(painter, { cover, tell, piece, tiles, tick, heroes }) {
  const { ready } = cover.hider;
  const spot = tellSpot(cover);
  const frames = picturesOf(tiles, tell?.sprite);
  const seed = Math.round(cover.x);
  const frame = tellFrame(frames, { tick, tell, seed, ready });
  if (tell?.peeks) {
    const { density } = tiles?.dress[tell.sprite] ?? {};
    drawPeek(painter, { cover, piece, frame, spot, tick, density });
    return;
  }

  drawPicture(painter.context, frame, { x: spot.x, bottom: spot.top + (tell?.sink ?? SINK) });
  if (tell) {
    drawDrops(painter, { tell, spot, tick, seed });
  }

  drawGlints(painter, { cover, spot, tick, heroes });
}

function drawFlush(painter, { cover, tell, tiles, tick, heroes }) {
  const frames = picturesOf(tiles, tell?.flush);
  const age = tick - cover.flushed.tick;
  if (tell?.fliesOff) {
    drawFlight(painter, { cover, frames, spot: tellSpot(cover), age, heroes });
    return;
  }

  const ticks = tell?.flushTicks ?? FLUSH_TICKS;
  const picture = frames[Math.floor(age / ticks)];
  if (!picture) {
    return;
  }

  const spot = tellSpot(cover);
  const height = picture.image?.height ?? 0;
  const share = age / (frames.length * ticks);

  drawPicture(painter.context, picture, flushPlace(tell, { age, spot, height, share }));
}

// what he carries stays over the edge as the bird it frightened flies off, until he leaps
const isSigned = ({ hider }) => Boolean(hider) && (!hider.fled || Boolean(hider.tell?.peeks));
const hasFlushed = ({ hider, flushed }) => Boolean(flushed) && (!hider || Boolean(hider.fled));

// what gives a hidden raider away over his cover's top, and what he leaves it with; behind the
// fighters, in front of the cover, or from behind it (`peeks`)
export function drawCoverTells(painter, { game, tiles, mission }) {
  const tick = game.tickCount;
  const heroes = heroesOf(game);
  const tellOf = (tell, cover) => tellUnder(tell, cover, game.terrain);

  for (const [index, cover] of (game.covers ?? []).entries()) {
    if (isSigned(cover)) {
      const tell = tellOf(cover.hider.tell, cover);
      const piece = tiles?.dress[mission?.covers?.[index]?.piece];
      drawHiding(painter, { cover, tell, piece, tiles, tick, heroes });
    }

    if (hasFlushed(cover)) {
      const tell = tellOf(cover.flushed.tell, cover);
      drawFlush(painter, { cover, tell, tiles, tick, heroes });
    }
  }
}
