import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { clamp } from '../../../lib/math.js';
import { drawRain } from './rain.js';

// rain that comes on or thins out as one walks (`feather`, px at each end) has no upright edge
export function spanShare({ from, to, feather }, x) {
  return feather ? clamp(Math.min(x - from, to - x) / feather, 0, 1) : 1;
}

// nor under a roof (`shelters`: [from, to, top, foot] of the zone), each wound the other way so the
// clip leaves it out; only its part inside the span, or what lies outside would be let in
function leaveOutShelters(context, effect, along) {
  for (const [from, to, top, foot = VIEW_HEIGHT] of effect.shelters ?? []) {
    const [left, right] = [Math.max(from, effect.from), Math.min(to, effect.to)];
    if (right > left) {
      context.rect(right - along, top, left - right, foot - top);
    }
  }
}

// clipped to one stretch of its zone, so the rain stops under a roof; a storm's front that comes on
// as the heroes do has a `parallax` of its own, less than 0 where it overtakes them from the left
export function drawRainSpan(painter, air) {
  const { effect, cameraX, game } = air;
  const along = cameraX * (effect.parallax ?? 1);
  const left = effect.from - along;
  const right = effect.to - along;
  // on a ride the zone scrolls past but its air stays on the screen, so a span's clip would
  // stand as a pale column of rain over the shaft
  if (game?.stage?.exit?.phase === 'ride' || right <= 0 || left >= VIEW_WIDTH) {
    return;
  }

  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(left, 0, right - left, VIEW_HEIGHT);
  leaveOutShelters(context, effect, along);
  context.clip();
  drawRain(painter, { ...air, shareAt: (x) => spanShare(effect, x + along) });
  context.restore();
}
