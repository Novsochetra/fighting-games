import { drawSwayingRope, ropeLean } from './carrier-life.js';
import { isDrawable } from './ride-art.js';

const TREMBLES = 1.4;

// a rope of its own picture (`rope`, a strip one turn long) repeats up from the knot, so it meets
// the knot on a whole turn wherever the top of the screen cuts it. On a deck struck aside (`sway`, how
// far the knot stands from under its head) each turn up leans back by its share, and under strain
// (`strain`, 0 to 1) the turns tremble, each on its own beat
function drawRopePicture(context, { image, x, skyY, footY, sway = 0, strain = 0, tick }) {
  for (let top = footY - image.height; top + image.height > skyY; top -= image.height) {
    const cut = Math.max(0, skyY - top);
    const up = Math.min(1, (footY - top - image.height) / Math.max(1, footY - skyY));
    const trembles = strain * TREMBLES * Math.sin(tick * 1.9 + top * 0.21);
    const left = Math.round(x - image.width / 2 - sway * up + trembles);
    context.drawImage(
      image,
      0,
      cut,
      image.width,
      image.height - cut,
      left,
      top + cut,
      image.width,
      image.height - cut,
    );
  }
}

// a hanging carrier's ropes run from its knot up off the top of the screen, or to a pulley in sight
// (`held`), where one that `ropeStills` hangs straight down
export function drawRopes(painter, { carrier, left, footY, look, colors, tick }) {
  const { skyY, held, sway, strain } = look;
  (carrier.ropes ?? []).forEach((offset, index) => {
    const x = left + offset;
    if (isDrawable(carrier.rope)) {
      const { image } = carrier.rope;
      drawRopePicture(painter.context, { image, x, skyY, footY, sway, strain, tick });

      return;
    }

    if (carrier.ropeSway) {
      const lean = held && carrier.ropeStills ? 0 : ropeLean(carrier, { tick, index });
      drawSwayingRope(painter, { x, top: skyY, foot: footY, lean, colors });

      return;
    }

    painter.use(colors.ropeEdge).rect(x - 1, skyY, 3, footY - skyY);
    painter.use(colors.rope).rect(x, skyY, 1, footY - skyY);
  });
}
