const CLOUDS = 170;

export function fallingSeen(weather, { isUnder, height }) {
  if (isUnder) {
    return { ...weather, rain: 0.3, snow: 1, wind: 0, dust: 0 };
  }

  return height > CLOUDS ? { ...weather, rain: 0, dust: 0 } : weather;
}
