import { VIEW_WIDTH } from '../../../config.js';
import { gustOf } from './gust-way.js';
import { floorsUnder } from './wind-floors.js';
import { blownTo } from './wind-path.js';

const SPEED = 3.4;
const FRAMES = 8;
const FRAME_TICKS = 5;
const SLICE = 2;
// the front, then two lesser ones: how far behind the front each runs, and which frame of its loop it is on
const BANKS = [
  { name: 'gust-bank', behind: 0, turn: 0 },
  { name: 'gust-tail', behind: 236, turn: 3 },
  { name: 'gust-tail', behind: 418, turn: 6 },
];
const REACH = 640;

// `images`: the bank, and the thin streaks (`low`) it is where little sand lies
function drawBank(context, { images, head, side, floors, settled }) {
  const { width } = images.bank;
  const isTurned = side > 0 && images.turned;
  for (let from = 0; from < width; from += SLICE) {
    const x = side > 0 ? head - from - SLICE : head + from;
    const spot = x > -SLICE && x < VIEW_WIDTH ? floors(x + SLICE / 2) : null;
    if (spot) {
      drawSlice(context, {
        ...{ image: spot.isBare ? images.low : images.bank },
        ...{ from: isTurned ? width - SLICE - from : from },
        ...{ x, spot, settled },
      });
    }
  }
}

function drawSlice(context, { image, from, x, spot, settled }) {
  const { height } = image;
  const sinks = spot.sinks + Math.round(Math.max(spot.closes, settled) * height);
  const shown = Math.min(height, height - sinks + spot.under);
  if (shown > 0) {
    const top = spot.row - height + 1 + sinks;
    context.drawImage(image, from, 0, SLICE, shown, x, top, SLICE, shown);
  }
}

function imageOf(sprites, key) {
  const image = sprites?.[key]?.image;

  return image?.width ? image : null;
}

function imagesOf(sprites, { tone, low, turned }, { name, frame, side }) {
  const isTurned = Boolean(turned) && side > 0;
  const own = `${tone ? `-${tone}` : ''}${isTurned ? '-turned' : ''}`;
  const bank = imageOf(sprites, `${name}${own}-${frame}`);

  return {
    turned: isTurned,
    bank,
    low: imageOf(sprites, `${low ?? `gust-low${own}`}-${frame}`) ?? bank,
  };
}

const settledOf = ({ settles }, { rests = 0 }) => (settles ? Math.min(1, rests / settles) : 0);

// what a gust drives before it, as its warning: a wide low bank of dust that rolls in along the floor it blows over, and
// lesser ones after it, each till it is off the screen. They go by behind the fighters and what lies on the road.
// `low`: the thin streaks of a road whose ledges are of another stone than the sand; `tone`: the banks a road has in the colour of its own stones;
// `turned`: its pictures have a turned one each for a gust to the right, as a slice of one that is drawn from its other end is
// not turned itself; `settles`: so many ticks after the wind lets go it has sunk into the floor (when left out it runs on off the screen);
// `tapers`: over so many px it thins out before each end of a floor, and none hangs over a step;
// `beforeStorm`: there is none once a boss's storm stands on the road, or his dust devils are lost in so much dust
export function drawGustBank(painter, { effect, tick, game, sprites }) {
  const gust = gustOf(game);
  const isCovered = effect.beforeStorm && Boolean(game.storm);
  if (!gust || isCovered || gust.since * SPEED > VIEW_WIDTH + REACH) {
    return;
  }

  const { side, since } = gust;
  const floors = floorsUnder(game, side, effect.tapers);
  const settled = settledOf(effect, gust);
  for (const { name, behind, turn } of BANKS) {
    const frame = (Math.floor(tick / FRAME_TICKS) + turn) % FRAMES;
    const images = imagesOf(sprites, effect, { name, frame, side });
    const head = Math.round(blownTo(since * SPEED - behind, side));
    if (images.bank) {
      drawBank(painter.context, { images, head, side, floors, settled });
    }
  }
}
