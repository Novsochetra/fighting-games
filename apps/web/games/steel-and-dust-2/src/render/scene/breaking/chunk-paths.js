const GRAVITY = 0.42;
// how much of its speed a stone keeps as it strikes: up again, and along
const SPRING = 0.28;
const DRAG = 0.55;
const ROLL = 16;
export const TURNS = 8;

const fallTicks = (drop, lift) => (lift + Math.sqrt(lift * lift + 2 * GRAVITY * drop)) / GRAVITY;

// when a chunk strikes the floor, hops once more, and lies still, counted from the break
export function timesOf(chunk, drop) {
  const strikes = fallTicks(Math.max(0, drop), chunk.lift);
  const hop = Math.min(2.6, (GRAVITY * strikes - chunk.lift) * SPRING);
  const lands = strikes + (2 * hop) / GRAVITY;

  return { strikes, hop, lands, rests: lands + ROLL };
}

function heightAt(chunk, { strikes, hop, lands }, { age, drop }) {
  if (age < strikes) {
    return drop + chunk.lift * age - 0.5 * GRAVITY * age * age;
  }

  const since = age - strikes;

  return age < lands ? hop * since - 0.5 * GRAVITY * since * since : 0;
}

function alongAt({ vx }, { strikes, lands }, age) {
  const thrown = vx * Math.min(age, strikes);
  const hopped = vx * DRAG * Math.max(0, Math.min(age, lands) - strikes);
  const rolled = Math.max(0, Math.min(1, (age - lands) / ROLL));

  return thrown + hopped + vx * DRAG * ROLL * (rolled - (rolled * rolled) / 2);
}

// where a chunk is so long after the break: how far along, how high over the floor it will lie on, and in which of its
// turns, the one it `lies` in last. `drop`: how far over that floor its foot was
export function chunkAt(chunk, { age, drop }) {
  const times = timesOf(chunk, drop);
  const left = Math.max(0, 1 - age / times.rests);
  const turn = chunk.lies + Math.round(chunk.turns * 1.6 * left);

  return {
    dx: chunk.dx + alongAt(chunk, times, age),
    up: Math.max(0, heightAt(chunk, times, { age, drop })),
    turn: ((turn % TURNS) + TURNS) % TURNS,
  };
}
