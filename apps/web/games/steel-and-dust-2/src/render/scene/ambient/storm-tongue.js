import { VIEW_WIDTH } from '../../../config.js';

// how long it takes to lean in over the roof
const COMES = 46;
const ROLLS = { name: 'storm-lean', frames: 8, ticks: 9 };
const TEARS = { name: 'storm-lean-torn', frames: 10, ticks: 4 };

// what is seen of a boss's tongue of dust on a tick: its strip, the frame of it, and which share of it is still out
// past the screen's side; null before it and after it
export function tongueAt(tongue, tick) {
  if (!tongue) {
    return null;
  }

  const [age, torn] = [tick - tongue.from, tick - tongue.tornAt];
  if (torn < 0) {
    const frame = Math.floor(age / ROLLS.ticks) % ROLLS.frames;

    return { ...ROLLS, frame, out: Math.max(0, 1 - age / COMES) ** 2 };
  }

  const frame = Math.floor(torn / TEARS.ticks);

  return frame < TEARS.frames ? { ...TEARS, frame, out: 0 } : null;
}

export function drawStormTongue(painter, { game, sprites }) {
  const shown = tongueAt(game.stormTongue, game.tickCount);
  const image = shown && sprites?.[shown.name]?.ready && sprites[shown.name].image;
  if (!image) {
    return;
  }

  const { context } = painter;
  const { width, height } = image;
  const wide = width / shown.frames;
  const x = VIEW_WIDTH - wide + Math.round(wide * shown.out);

  context.save();
  context.globalAlpha = 1;
  context.globalCompositeOperation = 'source-over';
  context.drawImage(image, shown.frame * wide, 0, wide, height, x, 0, wide, height);
  context.restore();
}
