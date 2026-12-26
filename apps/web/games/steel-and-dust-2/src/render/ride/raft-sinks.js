import { clamp } from '../../lib/math.js';
import { risenFor } from '../../sim/bosses/rising.js';
import { drawFx } from '../scene/ambient/fx-sprite.js';
import { drawDecks } from '../tiles/tile-decks.js';
import { drawLaps } from './raft-laps.js';
import { isDrawable } from './ride-art.js';

const FRAME_TICKS = 8;
const RING_TICKS = 7;
const STRIP = 4;
// its tipping is over this many times sooner than its sinking
const TIPS_SOON = 1.4;
// how much of the raft the lake leaves to be seen through the arches
const UNDER_WATER = 0.6;

// how far down a carrier that `sinks` is: it starts `after` so many ticks of the boss's coming and
// takes `ticks`; once the boss has come it is gone for good
export function sunkShare(game, { sinks } = {}) {
  if (!sinks || game.stage.waveIndex < 0) {
    return 0;
  }

  const surfaces = game.boss?.def.surfaces;
  if (surfaces) {
    return clamp((risenFor(game.boss) - sinks.after) / sinks.ticks, 0, 1);
  }

  return game.stage.spawnQueue.length > 0 ? 0 : 1;
}

const leftOf = (spot, image) => Math.round(spot.x + (spot.width - image.width) / 2);

function drawStrip(context, image, { left, wide, x, y, line }) {
  const dry = clamp(line - y, 0, image.height);
  if (dry > 0) {
    context.drawImage(image, left, 0, wide, dry, x + left, y, wide, dry);
  }

  const { height } = image;
  if (dry < height) {
    context.save();
    context.globalAlpha = UNDER_WATER;
    context.drawImage(image, left, dry, wide, height - dry, x + left, y + dry, wide, height - dry);
    context.restore();
  }
}

// how far its end is over the other as it goes: it tips, and lies level again on the bed
const tipOf = ({ tips }, share) => tips * Math.sin(Math.PI * Math.min(1, share * TIPS_SOON));

const raftLeft = (spot, { sinks }, share) => Math.round(spot.x - sinks.drifts * share);

const isOut = ({ quench }, share) => Boolean(quench) && share >= quench.from;

// its lamp burns till the lake throws the flame out of its bowl
function lookOf({ carrier }, { share, tick }) {
  const { sinks, picture } = carrier;
  if (isOut(sinks, share)) {
    return picture;
  }

  const burning = carrier.frames.filter(({ at = 0 }) => at >= (sinks.lit ?? 0));

  return burning[Math.floor(tick / FRAME_TICKS) % burning.length].picture;
}

const topOf = (spot, { sinks, top }, share) => spot.floor - top + sinks.rows * share ** 2;

function drawRaft(painter, { game, art, spot, share }) {
  const picture = lookOf(art, { share, tick: game.tickCount });
  if (!isDrawable(picture)) {
    return;
  }

  const { sinks } = art.carrier;
  const { image } = picture;
  const x = leftOf(spot, image) - Math.round(sinks.drifts * share);
  const y = topOf(spot, art.carrier, share);
  const tip = tipOf(sinks, share);
  const wide = tip ? STRIP : image.width;
  for (let left = 0; left < image.width; left += wide) {
    const strip = { left, wide: Math.min(wide, image.width - left), x };
    const lower = Math.round(y + tip * (1 - left / image.width));
    drawStrip(painter.context, image, { ...strip, y: lower, line: spot.floor + sinks.under });
  }
}

function drawSmoke(painter, { art, spot, share, fx }) {
  const { sinks } = art.carrier;
  if (!isOut(sinks, share)) {
    return;
  }

  const { from, smoke, ticks, lamp } = sinks.quench;
  const name = smoke[Math.floor(((share - from) * sinks.ticks) / ticks)];
  const image = fx?.[name]?.image;
  if (image) {
    const x = raftLeft(spot, art.carrier, from) + lamp[0] - (image.width >> 1);
    const y = Math.round(topOf(spot, art.carrier, from)) + lamp[1] - image.height;
    drawFx(painter, fx, name, { x, y, blend: 'source-over' });
  }
}

// the raft lies in the lake, so the paving stands before it, and what stands on the paving, and what
// has grown there (`grown`, each its picture, how far right of the raft's place it begins, its row)
function drawPaving(painter, { game, art, spot, fx, decks }) {
  const { curb } = art.opening;
  if (isDrawable(curb)) {
    painter.context.drawImage(curb.image, leftOf(spot, curb.image), spot.floor);
  }

  if (decks) {
    const { terrain, fighters, camera } = game;
    drawDecks(painter, { terrain, decks, cameraX: camera.x, fighters });
  }

  const { grown } = art.carrier.sinks;
  for (const { name, at, y } of grown ?? []) {
    drawFx(painter, fx, name, { x: spot.x + at, y, blend: 'source-over' });
  }
}

function drawRings(painter, { sinks, left, fx, tick }) {
  const frame = Math.floor(tick / RING_TICKS);
  sinks.rings.forEach((at, index) => {
    const name = `air-ring-${(frame + index) % 4}`;
    const width = fx?.[name]?.image?.width ?? 0;
    drawFx(painter, fx, name, { x: left + at - width / 2, y: sinks.line });
  });
}

// the raft the well's water carried up, lying behind the paving till it goes down again, its lamp
// still burning; true once this has drawn all there is of the carrier
export function drawSinking(painter, { game, art, spot, fx, decks }) {
  if (!art?.carrier?.sinks) {
    return false;
  }

  const share = sunkShare(game, art.carrier);
  if (share >= 1) {
    return true;
  }

  const x = raftLeft(spot, art.carrier, share);
  drawRaft(painter, { game, art, spot, share });
  drawSmoke(painter, { art, spot, share, fx });
  if (share > 0) {
    drawRings(painter, { sinks: art.carrier.sinks, left: x, fx, tick: game.tickCount });
  }

  drawLaps(painter, { x, wide: spot.width, floor: spot.floor, share, tick: game.tickCount });
  drawPaving(painter, { game, art, spot, fx, decks });

  return true;
}
