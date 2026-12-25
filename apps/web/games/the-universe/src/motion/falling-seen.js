const CLOUDS = 170;
const SHELTERED = 0.45;

export function fallingSeen(weather, { isUnder, height, shelter = 0 }) {
  if (isUnder) {
    return { ...weather, rain: 0.3, snow: 1, wind: 0, dust: 0 };
  }

  if (shelter > SHELTERED) {
    return { ...weather, rain: 0, dust: 0 };
  }

  return height > CLOUDS ? { ...weather, rain: 0, dust: 0 } : weather;
}
