const OVERLAP = 64;

export function stopsAlong({ from, to, screen }) {
  const last = Math.max(from, to - screen);
  const stops = [];
  for (let at = from; at < last; at += screen - OVERLAP) {
    stops.push(at);
  }

  return [...stops, last];
}
