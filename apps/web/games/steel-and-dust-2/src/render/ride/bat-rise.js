import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { riderDrift, riderFloor } from '../../sim/stage/ride-motion.js';
import { drawPlane } from '../scene/bat-stream/planes.js';
import { batSheet, drawBat, drawFlight } from './bat-flights.js';
import { drawPassingWeight, drawWind } from './passing-weight.js';
import { rideColors } from './ride-colors.js';

const FAR = { frames: 6, ticks: 4, pace: 2.2 };
const GREAT = { poses: [0, 1, 2, 3, 4, 3, 2, 1], ticks: 3, pace: 4.6 };

// the flights: how many bats, their sheet's rows of the small or the large, how far either side of
// the deck's middle they keep (those before the picture, of the screen's), how far they weave
const BEHIND = { count: 52, rows: [3, 5], wide: 50, weave: 9, paces: [1.7, 3.1], rush: 90 };
const AMONG = { count: 30, rows: [0, 2], wide: 58, weave: 11, paces: [2, 3.4], rush: 110 };
const BEFORE = { count: 36, rows: [0, 2], wide: 210, weave: 16, paces: [2.4, 4.2], rush: 130 };

const deckMiddle = (ride) =>
  ride.carrier.x + ride.carrier.width / 2 - ride.to.cameraX + riderDrift(ride);

// ticks since the first bat, and the row the shaft's rim stands on
export function riseOf({ ride, layout, show }) {
  return {
    elapsed: show.lasts - (ride.length - ride.time),
    until: show.lasts - show.last,
    rim: layout.scroll - layout.travel + ride.to.floor,
    middle: deckMiddle(ride),
  };
}

// the hundreds behind them: a column of small ones that climbs as one, its head coming up from
// below and its tail leaving the same way
function drawColumn(context, piece, { elapsed, until, middle }) {
  if (!piece?.ready || elapsed <= 0) {
    return;
  }

  const { image } = piece;
  const width = image.width / FAR.frames;
  const climbed = Math.round(elapsed * FAR.pace);
  const head = Math.max(0, VIEW_HEIGHT - climbed);
  const tail = Math.round(VIEW_HEIGHT - Math.max(0, elapsed - until) * FAR.pace);
  const from = (Math.floor(elapsed / FAR.ticks) % FAR.frames) * width;
  const left = Math.round(middle - width / 2);

  context.save();
  context.beginPath();
  context.rect(0, head, VIEW_WIDTH, Math.max(0, tail - head));
  context.clip();
  for (let top = -(climbed % image.height); top < VIEW_HEIGHT; top += image.height) {
    context.drawImage(image, from, 0, width, image.height, left, top, width, image.height);
  }

  context.restore();
}

// over the rim they turn for the plain: the stream's own band, mirrored, pours off to the right from
// where the way up opens, and sinks into place with the paving it leaves
function drawOutpour(context, art, { scene, show, rise }) {
  const { at, lasts, over, name } = show.outpour;
  const since = rise.elapsed - at;
  if (!art || since < 0) {
    return;
  }

  const from = Math.round(rise.middle);
  context.save();
  context.beginPath();
  context.rect(from, 0, VIEW_WIDTH, VIEW_HEIGHT);
  context.clip();
  context.translate(from + VIEW_WIDTH, rise.rim - over);
  context.scale(-1, 1);
  drawPlane(context, art, { name, clock: { since, end: lasts }, tick: scene.game.tickCount });
  context.restore();
}

function drawNearBats(context, sheet, { show, elapsed }) {
  for (const { at, x, way } of show.great) {
    const age = elapsed - at;
    const y = VIEW_HEIGHT + sheet.cell / 2 - age * GREAT.pace;
    if (age >= 0 && y > -sheet.cell) {
      const column = GREAT.poses[Math.floor(age / GREAT.ticks) % GREAT.poses.length];
      drawBat(context, sheet, { column, row: 0, x: x + way * age * 2.2, y, flip: way > 0 });
    }
  }
}

// the dark that comes with them, but for the round the lantern still lights
export function darkOf({ dark }, elapsed) {
  const [from, full, going, gone] = dark.ticks;
  const coming = (elapsed - from) / (full - from);

  return dark.most * Math.max(0, Math.min(1, coming, (gone - elapsed) / (gone - going)));
}

function drawDark(context, { scene, ride, show, rise }) {
  const piece = scene.backdrop.zoneScenes?.fx?.[show.dark.name];
  const alpha = darkOf(show, rise.elapsed);
  if (!piece?.ready || alpha <= 0) {
    return;
  }

  const { image } = piece;
  const [lampX, lampY] = show.dark.lamp;
  const x = Math.round(rise.middle + lampX - image.width / 2);
  const y = Math.round(riderFloor(ride) + lampY - image.height / 2);
  context.globalAlpha = alpha;
  context.drawImage(image, x, y);
  context.globalAlpha = 1;
}

// the hoist's way up among the bats leaving for the night: the counterweight comes down past it,
// the light goes, and they rise all round it, behind and before, and over the rim with it
export function drawBatRise(painter, stage) {
  const { context } = painter;
  const { scene, show, plane } = stage;
  const rise = riseOf(stage);
  const sheet = batSheet(scene, 'ride-bats', 44);

  if (plane === 'far') {
    drawColumn(context, scene.backdrop.zoneScenes?.fx?.['ride-bats-far'], rise);
    drawOutpour(context, scene.backdrop.bats, { ...stage, rise });
    drawFlight(context, sheet, { flight: BEHIND, rise });
    drawFlight(context, sheet, { flight: AMONG, rise });

    return;
  }

  const colors = rideColors(scene.theme);
  drawPassingWeight(painter, { ...stage, middle: rise.middle, colors });
  drawDark(context, { ...stage, rise });
  drawWind(painter, { elapsed: rise.elapsed, until: rise.until, colors });
  drawFlight(context, sheet, { flight: BEFORE, rise: { ...rise, middle: VIEW_WIDTH / 2 } });

  const great = batSheet(scene, 'ride-bat-great', 92);
  if (great) {
    drawNearBats(context, great, { show, elapsed: rise.elapsed });
  }
}
