import { drawText } from '../text/draw-text.js';

function heightOf({ y, time, big, rise = big ? 0.8 : 0.6 }) {
  const pop = time < 5 ? (5 - time) * 0.6 : 0;

  return y - Math.min(time, 14) * rise - pop;
}

const blinksOut = ({ time, big }) => time > (big ? 60 : 30) && (time >> 1) % 2;

// `edged` is for the words among the damage numbers (`big`), over a picture of their own colour, and
// `all` for the numbers too, on a road all of a pale colour. A `fine` one has no shadow under its edge
export function drawFloaters(painter, floaters, { edged, all } = {}) {
  for (const floater of floaters.filter((each) => !blinksOut(each))) {
    const { time, big, fine } = floater;
    const scale = (floater.size || 1) + (time < 3 && !big ? 1 : 0);
    drawText(painter, floater.text, {
      x: floater.x,
      y: heightOf(floater),
      color: floater.color,
      scale,
      align: 'center',
      edged: all || (edged && big),
      ...(fine && { shadow: null }),
    });
  }
}
