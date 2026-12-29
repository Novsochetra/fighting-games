import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { refreshPose } from '../../sim/pose/refresh-pose.js';
import { sideOfBoarder } from '../../sim/stage/ride-fights.js';
import { riderDrift, rideProgress } from '../../sim/stage/ride-motion.js';
import { drawFighter } from '../fighters/draw-fighter.js';
import { enemyTintOf } from '../fighters/zone-tint.js';

// how far a raider ducks behind a gallery's sill while he waits
const CROUCH = 9;
// ticks each picture of his breath stays
const BREATH = 13;

// the raiders in the galleries (`lurk`: { from, rise } as shares of the ride): ducked behind the
// sill until the cradle is near, then on their feet; the second stays till its turn to jump
export function lurkersOf(ride, art) {
  if (!art?.lurk) {
    return [];
  }

  const [fight] = ride.fights ?? [];
  if (!fight?.seen) {
    return (ride.boarders ?? [])
      .filter(({ wait, from }) => wait > 0 && from !== 'above')
      .map(({ raider, side }) => ({ kind: raider.kind, side, raider, crouch: 0, standing: true }));
  }

  const { from } = art.lurk;
  const progress = rideProgress(ride);
  if (progress < from) {
    return [];
  }

  const { rise } = art.lurk;
  const crouch = Math.round(CROUCH * (1 - clamp((progress - from) / (rise - from), 0, 1)));

  return fight.kinds.map((kind, i) => {
    const raider = fight.raiders?.[i];

    return { kind, side: sideOfBoarder(fight, i), raider, crouch, standing: crouch === 0 };
  });
}

function drawLurker(painter, { view, game, lurker, x, sill }) {
  const { raider, side, crouch, standing } = lurker;
  const breath = Math.floor(game.tickCount / BREATH) % 4;
  const fighter = {
    ...raider,
    x,
    y: sill + crouch,
    facing: -side,
    state: 'idle',
    animTime: game.tickCount,
    // on his feet he leans out over the sill, until he gathers himself to leap
    ...(standing && { leap: raider.leap ?? { strip: `${raider.kind}Wait`, frame: breath } }),
  };
  refreshPose(fighter);

  drawFighter(painter, {
    fighter,
    enemySheets: view.enemySheets,
    tickCount: game.tickCount,
    floor: fighter.y,
    zoneTint: enemyTintOf(game, view, fighter),
  });
}

// where a row of the wall is on the screen: a ride down brings it up from the foot, one up down from the top
export const rowOnScreen = (row, { direction, scroll, shaftHeight }) =>
  direction < 0 ? VIEW_HEIGHT - scroll + row : scroll - shaftHeight + row;

// they stand on the wall's own gallery floors (`lurk`: { row, spots: [left, right] }), so they cross
// the screen with it, cut off at the sill
export function drawLurkers(painter, { view, scene, ride, art, layout }) {
  const lurkers = lurkersOf(ride, art).filter(({ raider }) => raider);
  if (!lurkers.length) {
    return;
  }

  const { context } = painter;
  const { row } = art.lurk;
  const sill = rowOnScreen(row, layout);
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  context.beginPath();
  context.rect(0, 0, VIEW_WIDTH, Math.max(0, sill));
  context.clip();

  const { spots } = art.lurk;
  for (const lurker of lurkers) {
    const x = spots[lurker.side < 0 ? 0 : 1] + riderDrift(ride);
    drawLurker(painter, { view, game: scene.game, lurker, x, sill });
  }

  context.restore();
}
