import { VIEW_WIDTH } from '../../../config.js';
import { LIGHT } from '../../../data/gallop-light.js';
import { smoothstep } from '../../../lib/math.js';
import { drawStrip } from '../flood/water-sheet.js';

const eased = (gone) => smoothstep(gone / LIGHT.ease);

export function lightsOf({ way, marks }) {
  const shares = {};
  marks.forEach((mark, i) => {
    const [name, strength] = LIGHT.ofField[mark.field] ?? [];
    if (name) {
      const next = marks[i + 1];
      const share = eased(way - mark.way) * (next ? 1 - eased(way - next.way) : 1);
      shares[name] = Math.max(shares[name] ?? 0, share * strength);
    }
  });

  return shares;
}

export function drawLight({ context }, { gallop, sheets, cameraX }) {
  const { run, lake } = gallop;
  const from = Math.round(cameraX);
  const to = Math.min(from + VIEW_WIDTH, lake.to + LIGHT.past);
  const shift = from - Math.round((cameraX + run.way) * LIGHT.pace);

  for (const [name, share] of Object.entries(lightsOf(run))) {
    if (share > 0 && sheets?.ready[name]) {
      context.globalAlpha = share;
      drawStrip(context, sheets.images[name], { from, to, y: LIGHT.y, shift });
    }
  }

  context.globalAlpha = 1;
}
