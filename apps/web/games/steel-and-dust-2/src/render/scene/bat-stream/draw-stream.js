import { VIEW_WIDTH } from '../../../config.js';
import { streamShares, streamSpec } from '../../../sim/hazards/bat-stream.js';
import { drawDark } from './dark.js';
import { drawGreat, drawLoose, greatBats, looseBats } from './loners.js';
import { drawPlane, streamClock } from './planes.js';

const DARK = { behind: 0.56, over: 0.12 };
const HAIRS = 9;
const GUST = [96, 4];

const crossingOf = (game) =>
  game.batStream && game.batStream.phase !== 'calm' && streamSpec(game) ? game.batStream : null;

// the farthest bats, over the zone's sky and behind its road; in a zone they only fly over (`sky`)
// they are all there is of the stream but its nearer ranks, as high as they
export function drawStreamFar(painter, art, { game }) {
  const stream = art && crossingOf(game);
  if (!stream) {
    return;
  }

  const clock = streamClock(stream);
  const place = { clock, tick: game.tickCount };
  drawPlane(painter.context, art, { name: 'far', ...place });
  if (streamSpec(game).sky) {
    drawPlane(painter.context, art, { name: 'back', ...place });
  }
}

function lonersOf(stream) {
  const { phase, time, sent: seed } = stream;
  if (phase === 'clear') {
    return looseBats('last', { ticks: time, seed });
  }

  const ticks = phase === 'warn' ? time : stream.warn + time;

  return looseBats('first', { ticks, seed });
}

// behind the fighters, in world space: the light sinks, then the band itself pours over
export function drawStreamBehind(painter, art, { game, cameraX }) {
  const stream = art && crossingOf(game);
  if (!stream || streamSpec(game).sky) {
    return;
  }

  const { context } = painter;
  const { dark } = streamShares(game);
  if (dark > 0) {
    drawDark(context, art, { game, cameraX, share: dark * DARK.behind, x: cameraX });
  }

  const place = { clock: streamClock(stream), tick: game.tickCount, x: cameraX };
  drawPlane(context, art, { name: 'back', ...place });
  drawPlane(context, art, { name: 'mid', ...place });
  drawLoose(context, art, { bats: lonersOf(stream), x: cameraX });
}

// the hairs of its wind: long, middling and short ones and dust, low over the road
function drawGust(context, art, { tick, push }) {
  const sheet = art.sheets[art.spec.gust];
  if (!sheet.ready || push <= 0) {
    return;
  }

  context.globalAlpha = 0.75 * push;
  for (let i = 0; i < HAIRS; i++) {
    const row = i % 4;
    const span = VIEW_WIDTH + GUST[0] + (i % 3) * 40;
    const x = VIEW_WIDTH - ((tick * (9 + (i % 5)) + i * 131) % span);
    const y = 62 + ((i * 47) % 118) + Math.round(Math.sin(tick * 0.07 + i) * 2);
    context.drawImage(sheet.image, 0, row * GUST[1], ...GUST, Math.round(x), y, ...GUST);
  }
}

// before everything, in the picture's own space: a thin veil of the dark, the wind, the great bats
export function drawStreamFront(painter, art, { game, cameraX }) {
  const stream = art && crossingOf(game);
  if (!stream || streamSpec(game).sky) {
    return;
  }

  const { context } = painter;
  const { dark, push } = streamShares(game);
  context.save();
  if (dark > 0) {
    drawDark(context, art, { game, cameraX, share: dark * DARK.over, cut: false });
  }

  drawGust(context, art, { tick: game.tickCount, push });
  context.globalAlpha = 1;
  drawGreat(context, art, greatBats({ ...streamClock(stream), seed: stream.sent }));
  context.restore();
}
