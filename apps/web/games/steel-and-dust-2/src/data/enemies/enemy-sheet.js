const REGULAR = { frameWidth: 128, frameHeight: 80, feetX: 64, feetY: 76 };

// one PNG per enemy in assets/sprites/enemies/ with a row per strip, in the order listed;
// "attack 9/4" is a strip of 9 frames whose frame 4 holds while the hitbox is out
export function sheet(file, spec, size = REGULAR) {
  const strips = {};
  spec.split(', ').forEach((entry, row) => {
    const [name, counts] = entry.split(' ');
    const [frames, strike] = counts.split('/').map(Number);
    strips[name] = strike === undefined ? { row, frames } : { row, frames, strike };
  });

  return { file, ...size, strips };
}

// the boss sheets drawn for the missions share one layout and differ in their strike frames
export function bossStrips(attackStrike, slamStrike) {
  return `idle 4, walk 8, attack 9/${attackStrike}, hurt 4, ko 9, slam 9/${slamStrike}, charge 8`;
}
