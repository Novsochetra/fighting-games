import { drawText } from '../text/draw-text.js';

// ticks until it hangs still
export const RISES = 14;

export function heightOf({ y, time, big, rise = big ? 0.8 : 0.6 }) {
  const pop = time < 5 ? (5 - time) * 0.6 : 0;

  return y - Math.min(time, RISES) * rise - pop;
}

export const scaleOf = ({ size, time, big }) => (size || 1) + (time < 3 && !big ? 1 : 0);

export const isBlinkedOut = ({ time, big }) => time > (big ? 60 : 30) && (time >> 1) % 2 === 1;

// damage numbers rise, pop in big for a moment, and blink before they vanish. `edged` is for the words among
// them (`big`), over a picture of their own colour, and `all` for the numbers too, on a road all of a pale
// colour. A `fine` one has no shadow under its edge
export function drawFloaters(painter, floaters, { edged, all } = {}) {
  for (const floater of floaters.filter((each) => !isBlinkedOut(each))) {
    const { text, x, color, big, fine } = floater;
    drawText(painter, text, {
      ...{ x, y: heightOf(floater), scale: scaleOf(floater) },
      ...{ color, align: 'center', edged: all || (edged && big) },
      ...(fine && { shadow: null }),
    });
  }
}
