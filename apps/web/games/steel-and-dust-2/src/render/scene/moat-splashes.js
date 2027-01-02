import { washNamed } from '../../data/lake-washes.js';
import { fxLength } from '../../data/fx-sprites.js';
import { drawFxFrame, fxFrameAt } from '../fx/fx-sheets.js';

function risesIn(span, summon) {
  const { kind, time, x } = summon;

  return kind === 'splash' && time > 0 && x >= span.from && x < span.to;
}

// the splashes of bodies fallen in this stretch of the moat, drawn with its water, behind the road
export function drawMoatSplashes(painter, span, { summons, sheets }) {
  const { splash: name, splashScale } = washNamed(span.wash);
  const isUp = (summon) => risesIn(span, summon) && summon.time < fxLength(name);
  for (const splash of summons.filter(isUp)) {
    drawFxFrame(painter, sheets, {
      name,
      frame: fxFrameAt(name, splash.time),
      x: splash.x,
      y: splash.y,
      scale: splashScale ?? splash.scale,
    });
  }
}
