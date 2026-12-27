import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

// how long each of his poses shows; before the first he is only guessed at
const BEAT = { ticks: 12, faint: 8 };
const FAINT = 4;
// painted at two pixels to a world pixel, as the boss himself, and cut so that his eye is in the middle: the whole of him, and
// the gold of his head (pk_court_painted_storm_shade.py)
const SHADE = { width: 150, height: 150 };
const HEAD = { width: 48, height: 48 };
// how far his wing on the open side goes, without the heads of dust that bulge out past the line its front stands on
const REACH = 50;

const beatFrame = (age) =>
  age < BEAT.faint ? FAINT : Math.floor((age - BEAT.faint) / BEAT.ticks) % FAINT;

// where his eye is on the screen: so deep in the dust that the wing on the open side is in it whole, as the
// edge of the dust would cut it on an upright
export function eyeAt(x, storm) {
  if (x < VIEW_WIDTH / 2) {
    return storm?.left ? Math.min(x, storm.left - REACH) : x;
  }

  return storm?.right ? Math.max(x, VIEW_WIDTH - storm.right + REACH) : x;
}

// how much of his gold gleams: his eye and his beak, and then his crown as well, which flickers just before he comes
const gleamOf = ({ share, tick }) => (share < 0.5 ? 0 : 1 - (Math.floor(tick / 4) % 2));

export function drawStormEyes(painter, { game, sprites }) {
  const eyes = game.stormEyes;
  if (!eyes || game.tickCount >= eyes.until) {
    return;
  }

  const age = game.tickCount - eyes.from;
  const x = eyeAt(eyes.x - game.camera.x, game.storm);
  const look = { flip: x > VIEW_WIDTH / 2, blend: 'source-over' };
  const middle = ({ width, height }) => ({ x: x - width / 2, y: eyes.y - height / 2 });
  const pose = beatFrame(age);
  drawFx(painter, sprites, `krut-shade-${pose}`, { ...middle(SHADE), ...SHADE, ...look });

  if (pose !== FAINT) {
    const gleam = gleamOf({ share: age / (eyes.until - eyes.from), tick: game.tickCount });
    drawFx(painter, sprites, `krut-glint-${pose}-${gleam}`, { ...middle(HEAD), ...HEAD, ...look });
  }
}
