import { VIEW_WIDTH } from '../../config.js';

const BEAT = 5;
// the first picture is the bird at rest, the others its wings up, level and down
const HOP = 4;

// off along the road and up, slowly at first: how far it has come
export const flownBy = (age) => ({
  along: age * 1.3 + age * age * 0.014,
  up: age * 0.3 + age * age * 0.011,
});

const ways = new WeakMap();

// it goes away from whoever startled it, and holds to that
function wayOf(cover, heroes) {
  if (!ways.has(cover.flushed)) {
    const near = [...heroes].sort(
      (one, two) => Math.abs(one.x - cover.x) - Math.abs(two.x - cover.x),
    );
    ways.set(cover.flushed, near[0]?.x > cover.x ? -1 : 1);
  }

  return ways.get(cover.flushed);
}

export function drawFlight(painter, { cover, frames, spot, age, heroes }) {
  const { along, up } = flownBy(age);
  const frame =
    age < HOP ? frames[0] : frames[1 + (Math.floor((age - HOP) / BEAT) % (frames.length - 1))];
  if (along > VIEW_WIDTH || !frame?.ready) {
    return;
  }

  const { context } = painter;
  const { width, height } = frame.image;
  const way = wayOf(cover, heroes);

  context.save();
  context.translate(Math.round(spot.x + way * along), Math.round(spot.top - up) - height);
  context.scale(way, 1);
  context.drawImage(frame.image, -Math.round(width / 2), 0);
  context.restore();
}
