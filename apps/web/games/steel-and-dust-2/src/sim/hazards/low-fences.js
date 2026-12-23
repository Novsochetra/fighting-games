// the thickets of the Ap's court are trodden low: a hero jumps over them, where the raiders' own
// fences hold whoever is on their side of them, in the air or not
const LOW = 24;

export function lowerFences(game, { left, right }) {
  for (const fence of game.fences.filter(({ x }) => x >= left && x <= right)) {
    fence.low = true;
  }
}

// who flies minds them their own way (sim/bosses/ap-thorns.js)
export const passesOver = (fence, fighter) =>
  Boolean(fighter.def?.floats) || Boolean(fence.low && fighter.y < fence.y - LOW);

// a blow meant for her spares the thorns beside her, or a hero would break down their best help
// without a thought; one struck while she is elsewhere counts. Held a little longer than any blow
// stills her
const SPARED = { near: 56, ticks: 14 };

export function spareFencesNear(game, { x }) {
  for (const fence of game.fences) {
    if (fence.low && Math.abs(fence.x - x) < SPARED.near) {
      fence.cooldown = Math.max(fence.cooldown, SPARED.ticks);
    }
  }
}
