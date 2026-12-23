import { AP_LASH } from '../../data/ap.js';
import { drawFlare, drawFlareRays, drawKindleRing } from './ap-kindle-light.js';
import { drawBurst, drawFalseLight, drawWispMark } from './ap-lights.js';
import { drawApMist } from './ap-mist.js';
import { drawMistRound } from './ap-mist-round.js';
import { drawStone, drawStoneMark } from './ap-stone.js';
import { drawWisp } from './ap-wisp.js';
import { drawHalo, drawPainted } from './ghost-glow.js';

// the painted edge is an arc round the tips of her hair: its middle lies this far behind them, or so far behind the
// stone they are stopped by, and nearer to her than `least` it is not seen, or it would lie across her face
const EDGE = { back: 4, stopped: 14, least: 34 };

// the light on her hair as it sweeps out level (the hair is her own sheet's): a bright edge at its end
function drawLash(painter, lash, { fx }) {
  const { x, from, reach, direction, time, turned, seenAt: y } = lash;
  const back = reach < AP_LASH.reach ? EDGE.stopped : EDGE.back;
  const ahead = Math.abs(x - from) - back;
  if (ahead < EDGE.least) {
    return;
  }

  const left = Math.min(1, Math.ceil((AP_LASH.life - time + 1) / 2) / 3);
  const edge = { x: from + direction * ahead, y, alpha: left, flip: direction < 0 };
  if (!drawPainted(painter, fx, turned ? 'ap-lash-turned' : 'ap-lash', edge)) {
    drawHalo(painter, { x, y, wide: 8, tall: 24, alpha: left, hue: turned ? 'turned' : 'cold' });
  }
}

function drawNothing() {}

// the road's painted lights and its standing thorns, for whoever can use them
const withRoad = (draw) => (painter, shot, _sheets, road) =>
  draw(painter, shot, { fx: road?.backdrop?.zoneScenes?.fx, fences: road?.fences ?? [] });

export const AP_HAZARD_DRAWERS = {
  apLash: withRoad(drawLash),
  apWisp: drawWisp,
  apBurst: withRoad(drawBurst),
  apRing: drawNothing,
  apFlare: drawFlareRays,
  apStone: withRoad(drawStone),
  apFalseLight: drawFalseLight,
  apMist: withRoad(drawMistRound),
};

// and what of them lies on the floor, under everyone's feet
export const AP_GROUND_MARKS = {
  apWisp: drawWispMark,
  apRing: withRoad(drawKindleRing),
  apFlare: drawFlare,
  apStone: drawStoneMark,
  apMist: withRoad(drawApMist),
};
