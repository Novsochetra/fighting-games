export function lastFrame(sprite, name) {
  return sprite.strips[name].frames - 1;
}

// the strip restarts whenever the state or the strip changes; one of a road's own crew plays a loop so
// many frames on (`phase`, stage/crew.js)
export function play(fighter, sprite, [name, ticksPerFrame, loop]) {
  const key = `${fighter.state}:${name}`;
  if (fighter.spriteName !== key) {
    fighter.spriteName = key;
    fighter.spriteStart = fighter.animTime;
  }

  const frame = Math.floor((fighter.animTime - fighter.spriteStart) / ticksPerFrame);
  const count = sprite.strips[name].frames;

  return [name, loop ? (frame + (fighter.phase ?? 0)) % count : Math.min(count - 1, frame)];
}

// a move with a timeline of its own starts each frame of its strip on the tick it names; while it
// is active it may loop a run of frames instead, for as long as a rush or a daze lasts, and its
// `frameOrder` may play the strip back on itself (a body falling to rubble and building back up)
export function timelineFrame({ frameAt, frameOrder, loopFrames, startup, active }, moveTime) {
  if (loopFrames && moveTime >= startup && moveTime < startup + active) {
    const [first, last, ticks] = loopFrames;
    return first + (Math.floor((moveTime - startup) / ticks) % (last - first + 1));
  }

  let frame = 0;
  while (frame + 1 < frameAt.length && frameAt[frame + 1] <= moveTime) {
    frame++;
  }

  return frameOrder ? frameOrder[frame] : frame;
}
