const LAST_NUMBER_KEY = 9;

const worldsLeft = (planets) => (planets ?? []).filter((planet) => !planet.lost);

export const worldOfNumber = (planets, number) => worldsLeft(planets)[number - 1] ?? null;

export function numberOfWorld(planets, world) {
  const number = worldsLeft(planets).indexOf(world) + 1;

  return number > 0 && number <= LAST_NUMBER_KEY ? number : null;
}
