import { drawText } from '../text/draw-text.js';

function heightOf({ y, time, big }) {
  const pop = time < 5 ? (5 - time) * 0.6 : 0;

  return y - Math.min(time, 14) * (big ? 0.8 : 0.6) - pop;
}

const blinksOut = ({ time, big }) => time > (big ? 60 : 30) && (time >> 1) % 2;

// `edged` is for the words among the damage numbers (`big`), over a picture of their own colour
export function drawFloaters(painter, floaters, { edged } = {}) {
  for (const floater of floaters.filter((each) => !blinksOut(each))) {
    const { time, big } = floater;
    const scale = (floater.size || 1) + (time < 3 && !big ? 1 : 0);
    drawText(painter, floater.text, {
      x: floater.x,
      y: heightOf(floater),
      color: floater.color,
      scale,
      align: 'center',
      edged: edged && big,
    });
  }
}
