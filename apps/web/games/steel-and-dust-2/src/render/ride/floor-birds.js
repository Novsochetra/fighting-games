import { isDrawable } from './ride-art.js';

const WINGBEAT = 3;
// flat, as they sit near the top of the screen and would be out of it at once
const FLIES = [1.7, -0.5];
const SITS_PERIOD = 26;
const QUIET = [[0]];

// what a bird does while it sits: its own round of pictures (`birds.sits`), so no two do the same at once
export function sittingFrame(sits, { index, tick }) {
  const round = sits[index % sits.length];

  return round[Math.floor(tick / SITS_PERIOD) % round.length];
}

// birds by a floor that gives way (`birds.at`, their feet from the hole's left edge and the walk line) sit
// there until it first cracks under the heroes, and are off up and to the right, one a little behind another
export function birdAt([x, y], { ride, index, frames, tick = 0, sits = QUIET }) {
  const flown = Math.max(0, (ride?.time ?? 0) - index * 5);
  if (!ride || flown === 0) {
    return { frame: sittingFrame(sits, { index, tick }), x, y };
  }

  const [across, up] = FLIES;

  return {
    frame: 1 + (Math.floor(flown / WINGBEAT) % (frames - 1)),
    x: x + Math.round(across * flown * (1 + index * 0.12)),
    y: y + Math.round(up * flown),
  };
}

export function drawFloorBirds(painter, { spot, birds, ride, tick }) {
  const { frames, at, sits, flying = frames.length } = birds;
  at.forEach((place, index) => {
    const { frame, x, y } = birdAt(place, { ride, index, frames: flying, tick, sits });
    const picture = frames[frame];
    if (isDrawable(picture)) {
      const { image } = picture;
      const left = spot.x + x - Math.round(image.width / 2);
      painter.context.drawImage(image, left, spot.floor + y - image.height);
    }
  });
}
