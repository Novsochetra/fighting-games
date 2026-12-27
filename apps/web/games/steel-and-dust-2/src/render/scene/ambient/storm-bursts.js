import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

const FRAMES = 6;
const FRAME_TICKS = 4;
const LASTS = FRAMES * FRAME_TICKS;
// the burst's root a little inside the dust, its middle at the height of a man's chest
const PLACE = { x: -68, y: -46 };
// a boss tears it open higher up as well, a little later and with a lesser burst of its own
const GREAT = { scale: 1.2, up: 38, in: 9, later: 7 };
const LOOKS = ['storm-burst', 'storm-burst-b'];
// nobody goes farther than this between two looks: a boss who does is set down at the other end, unseen
const STEP = 40;

const newSide = () => ({ inside: new WeakMap(), bursts: [] });
const sides = { left: newSide(), right: newSide() };

function burstsOf({ y, scale = 1 }, { tick, look }) {
  const first = { tick, y, look, x: 0 };
  const second = { tick: tick + GREAT.later, y: y - GREAT.up, look: 1 - look, x: GREAT.in };

  return scale > GREAT.scale ? [first, second] : [first];
}

// who went through the front since it was last looked at; the first look only notes where each is
export function noteCrossings(side, { fighters, front, tick }) {
  const seen = side.bursts.filter((burst) => Math.abs(tick - burst.tick) < LASTS);
  const passed = fighters.filter(({ body, x }) => {
    const now = { x, isInside: x > front };
    const before = side.inside.get(body);
    side.inside.set(body, now);

    return Boolean(before) && before.isInside !== now.isInside && Math.abs(before.x - x) < STEP;
  });

  const thrown = passed.flatMap((one, i) => burstsOf(one, { tick, look: i % LOOKS.length }));
  side.bursts = [...seen, ...thrown];

  return side.bursts;
}

// dust thrown out of the front where somebody breaks out of it or into it; it stays at the front as he goes
// on. Seen, as the front is, as if it came in from the right
export function drawStormBursts(painter, { sprites, game, front, tick, side }) {
  const across = (x) => (side === 'left' ? VIEW_WIDTH - x : x);
  const fighters = game.fighters
    .filter(({ state }) => state !== 'ko')
    .map((body) => ({ body, x: across(body.x - game.camera.x), y: body.y, scale: body.scale }));

  const bursts = noteCrossings(sides[side], { fighters, front, tick });
  for (const burst of bursts.filter((one) => one.tick <= tick)) {
    const frame = Math.floor((tick - burst.tick) / FRAME_TICKS);
    const box = { x: front + PLACE.x + burst.x, y: burst.y + PLACE.y, blend: 'source-over' };
    drawFx(painter, sprites, `${LOOKS[burst.look]}-${frame}`, box);
  }
}
