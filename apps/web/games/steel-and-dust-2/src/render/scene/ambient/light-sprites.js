import { VIEW_WIDTH } from '../../../config.js';
import { shareOver } from '../../../lib/math.js';
import { tileHash } from '../../tiles/tile-cells.js';
import { turnShare } from '../boss-turn.js';
import { stirOf } from '../last-fall.js';
import { cloudFlashAt } from './cloud-flash.js';
import { drawFx } from './fx-sprite.js';
import { glowOf } from './lamp-glow.js';
import { shareShown } from './loops.js';
import { waterRowAt } from './water-row.js';

// a rim the lightning lays on what stands against the sky (`flash`: the zone's own `cloudFlash`)
// shows only while that flash lasts, as bright as it is
function strengthAt(light, { tick, index }) {
  if (light.flash) {
    return light.alpha * (cloudFlashAt(light.flash, tick)?.strength ?? 0);
  }

  if (light.pulse) {
    const depth = light.depth ?? 0.45;
    const breath = Math.sin((tick / light.pulse) * Math.PI * 2 + index * 1.7);

    return light.alpha * (1 - depth + depth * breath);
  }

  // a lamp in pixel art goes from one whole tone to the next
  if (light.tones) {
    return light.alpha * light.tones[Math.floor(tick / light.period + index) % light.tones.length];
  }

  const swing = light.flicker ?? 0.12;

  return light.alpha * (1 - swing + swing * Math.sin(tick * 0.07 + index * 1.7));
}

const onPlate = (light, cameraX) => cameraX * (light.parallax ?? 1);

// half a frame of a lantern's swing, which its light is in the middle of
const HALF_BEAT = 8;

// a lamp that swings on its rope starts on a beat of its own (tiles/tile-live.js), by where its
// picture stands (`hangs`: its left side from the zone's, and its top)
function startOf({ hangs, period }, { index, zoneLeft = 0 }) {
  if (!hangs) {
    return (index * 1.7) / (Math.PI * 2);
  }

  const [left, top] = hangs;

  return ((tileHash(zoneLeft + left, top) % period) - HALF_BEAT) / period;
}

// light that comes through leaves moves with them (`sway`: how far to each side, and how often)
const swayOf = ({ sway }, look) =>
  sway ? sway.reach * Math.sin((look.tick / sway.period + startOf(sway, look)) * Math.PI * 2) : 0;

const burns = (light, game) => !light.whenReady || Boolean(game?.stage?.exit);

function boxOf({ light, index }, air) {
  const image = air.sprites?.[light.name]?.image;
  const width = light.width ?? image?.width ?? 0;
  const swayed = light.x + swayOf(light, { ...air, index });
  const x = swayed - onPlate(light, air.cameraX) - width / 2;

  return { x, y: light.y, width, height: light.height ?? image?.height };
}

// a lamp the flood reaches burns only while that lies under it (`shows`, as a loop's)
function shareLit(light, { game, zoneLeft = 0 }) {
  const line = light.shows ? waterRowAt(game, zoneLeft + light.x) : null;

  return line === null ? 1 : shareShown(light, line);
}

// what comes into sight with the road (`seen`: the camera's offsets it comes up over, then those it goes out over)
export function shareSeen({ seen }, cameraX) {
  if (!seen) {
    return 1;
  }

  return shareOver(seen.slice(0, 2), cameraX) * (1 - shareOver(seen.slice(2), cameraX));
}

// how much of it shows where its zone's air gives way to the next one's (`lit` effects, scene-air.js)
function shareAcross(light, middle, shares) {
  if (!shares) {
    return 1;
  }

  return light.parallax === undefined ? shares.onSpot(middle) : shares.plate;
}

// the pale light a frightened lamp shrinks to (`cold`, a picture of its own) in the middle of its own
function drawCold(painter, { light, box, sprites, alpha }) {
  const { width = 0, height = 0 } = sprites?.[light.cold]?.image ?? {};
  const x = box.x + (box.width - width) / 2;
  const y = box.y + (box.height - height) / 2;

  drawFx(painter, sprites, light.cold, { x, y, alpha });
}

function drawLight(painter, { light, index, stir }, air) {
  const { tick, sprites } = air;
  const box = boxOf({ light, index }, air);
  if (box.x >= VIEW_WIDTH || box.x + box.width <= 0) {
    return;
  }

  const { warm, cold } = glowOf(light, air);
  const across = shareAcross(light, box.x + box.width / 2, air.shares);
  const shown = shareSeen(light, air.cameraX) * across;
  const alpha = strengthAt(light, { tick, index }) * shareLit(light, air) * warm * stir * shown;
  if (alpha > 0) {
    drawFx(painter, sprites, light.name, { ...box, alpha, blend: light.blend });
  }

  if (light.cold && cold > 0) {
    drawCold(painter, { light, box, sprites, alpha: light.alpha * cold * shown });
  }
}

// one that belongs to a lamp of its zone (`lamp`, its place in the zone's `lamps`) burns as that does,
// and the light a fight's turn brings (`turns`) comes up with the rest of it, not all at once
export function drawLightSprites(painter, air) {
  const { effect, game } = air;
  const stir = stirOf(effect.stirs, game) * (effect.turns ? turnShare(game) : 1);
  effect.lights.forEach((light, index) => {
    if (burns(light, game)) {
      // a light with a `beat` of its own keeps it when another goes from the list
      drawLight(painter, { light, index: light.beat ?? index, stir }, air);
    }
  });
}
