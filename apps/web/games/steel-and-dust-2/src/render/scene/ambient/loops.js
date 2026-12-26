import { VIEW_WIDTH } from '../../../config.js';
import { clamp } from '../../../lib/math.js';
import { isConvoy } from '../../../sim/hazards/boat-motion.js';
import { sailing } from '../boats-under-way.js';
import { drawFall } from './falling-water.js';
import { drawFx } from './fx-sprite.js';
import { byLamp } from './lamp-glow.js';
import { playingFrame } from './playing-frame.js';
import { bracingShare, drawOpening, openedBy } from './ride-opening.js';
import { waterRowAt } from './water-row.js';

// where a loop stands on the screen: `x` is its middle, `y` its top row or `foot` the row it stands
// on, counted with the camera as a layer of its `parallax` is laid, so it never slips on its layer
function loopBox(loop, { image, cameraX }) {
  const { width = image.width, height = image.height } = loop;
  const x = Math.round(loop.x - cameraX * (loop.parallax ?? 1)) - (width >> 1);

  return { x, y: loop.y ?? loop.foot - height, width, height };
}

function liftedBox(loop, { image, cameraX, line }) {
  const spot = loopBox(loop, { image, cameraX });

  return loop.onWater ? { ...spot, y: spot.y + line } : spot;
}

// one that lies on the water (`onWater`: a lamp's light under it) counts its rows from the line the
// flood has reached there, and one that `shows` by it stays on its own; null where there is no water
// for it
function lineUnder({ onWater, shows, x }, { game, zoneLeft = 0 }) {
  return onWater || shows ? waterRowAt(game, zoneLeft + x) : 0;
}

const comeFrom = (none, all, line) => clamp((line - none) / (all - none), 0, 1);

// one that lies on the water may show only while that stands high, or low (`shows`): none of it with
// the line on the first row, all of it on the second; with four, only between them (a lamp steams as
// the flood goes over it): all of it up to the third row, none by the last
export function shareShown({ shows }, line) {
  if (!shows) {
    return 1;
  }

  const [none, all, still, gone] = shows;
  const shown = comeFrom(none, all, line);

  return gone === undefined ? shown : Math.min(shown, comeFrom(gone, still, line));
}

// one may come on as the heroes go (`comesOn`: from and to, the camera's offset into the zone): rain
// is lit by a lamp only once it falls
function shareCome({ comesOn }, cameraX) {
  return comesOn ? clamp((cameraX - comesOn[0]) / (comesOn[1] - comesOn[0]), 0, 1) : 1;
}

// one `aboard` the heroes' own boat (its lamp's light on the water) goes with it, its `x` counted from
// the deck's left end, some of it only while she sails (`underWay`: her wash); null where there is none
function whereNow(loop, { game, zoneLeft = 0 }) {
  if (!loop.aboard) {
    return loop;
  }

  const boat = game?.boats?.find(isConvoy);

  return boat && (!loop.underWay || sailing(boat))
    ? { ...loop, x: Math.round(boat.x) - zoneLeft + loop.x }
    : null;
}

const onScreen = ({ x, width }) => x < VIEW_WIDTH && x + width > 0;

// one drawn behind a layer thins out with it (`air.share`, ../layer-air.js)
function strengthOf({ loop, line, share }, air) {
  const shown = shareShown(loop, line) * shareCome(loop, air.cameraX);
  const lit = bracingShare(loop, air.game) * share * (air.share ?? 1);

  return (loop.alpha ?? 1) * shown * lit;
}

function drawLoop(painter, placed, air) {
  const { loop, share } = byLamp(placed, air);
  const name = playingFrame(loop, air.tick);
  const piece = air.sprites?.[name];
  const line = lineUnder(loop, air);
  if (!piece?.ready || line === null) {
    return;
  }

  const box = liftedBox(loop, { image: piece.image, cameraX: air.cameraX, line });
  if (!onScreen(box)) {
    return;
  }

  if (loop.fall) {
    drawFall(painter, { loop, piece, box }, air);

    return;
  }

  if (loop.opens) {
    const from = { x: Math.round(loop.opens.x - air.cameraX), y: loop.opens.y };
    const reach = openedBy(loop, air.game);
    drawOpening(painter.context, { image: piece.image, box, from, reach });

    return;
  }

  const alpha = strengthOf({ loop, line, share }, air);
  const look = { alpha, blend: loop.blend ?? 'source-over', flip: loop.flip };
  drawFx(painter, air.sprites, name, { ...box, ...look });
}

// pictures that play on their spot for ever, each on a beat of its own (`period`, `phase`): water
// running off a wall, a fall and its foam, an animal on a far layer
export function drawLoops(painter, air) {
  for (const loop of air.effect.loops) {
    const placed = whereNow(loop, air);
    if (placed) {
      drawLoop(painter, placed, air);
    }
  }
}
