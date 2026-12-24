const WINDOW = 0.32;

export function createDoubleTap(now) {
  let last = -Infinity;

  return () => {
    const time = now();
    const isDouble = time - last < WINDOW;
    last = isDouble ? -Infinity : time;

    return isDouble;
  };
}
