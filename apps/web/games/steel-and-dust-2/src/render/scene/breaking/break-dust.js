const FRAMES = 9;
const FRAME_TICKS = 5;
// the row of a dust picture that lies on the floor, up from its last one
const SETTLES = { 'stone-burst': 5, 'dust-ring': 1, 'stone-spill': 57 };

// a burst of dust off the floor (`stone-burst`), one that runs out over it to both sides (`dust-ring`), or what pours out of
// a roof from its underside (`floor`) down (`stone-spill`), none of it left of `from`, where a wall stands, nor under the row
// `until`, where that dust lands
export function drawDust(context, fx, { name, x, floor, age, from = -Infinity, until = Infinity }) {
  const image = fx?.[`${name}-${Math.floor(age / FRAME_TICKS)}`]?.image;
  if (age < 0 || age >= FRAMES * FRAME_TICKS || !image?.width) {
    return;
  }

  const left = Math.max(from, Math.round(x - image.width / 2));
  const top = floor - image.height + SETTLES[name];
  const shown = Math.min(image.height, until - top);
  if (shown > 0) {
    const { width } = image;
    context.drawImage(image, 0, 0, width, shown, left, top, width, shown);
  }
}
