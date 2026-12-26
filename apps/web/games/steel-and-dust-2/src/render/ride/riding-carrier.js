import { RENDER_SCALE } from '../../config.js';
import { strainOf } from '../../sim/stage/ride-jam.js';
import { isOnRope } from '../../sim/stage/ride-leap.js';
import { windState } from '../../sim/stage/wind.js';
import { drawCarrier } from './carrier.js';
import { drawLastLight } from './exit-cue.js';
import { rideColors } from './ride-colors.js';
import { ropeHeld, ropeSkyRow } from './ride-layout.js';
import { drawUnderRiders } from './ride-life.js';

// how hard a raider coming down the rope strains it
const ROPE_TAKEN = 0.7;

// the carrier under the heroes, a lift's lotus glowing all the way up
export function drawRidingCarrier(painter, { scene, ride, art, layout, offsetY, sway, lowerAt }) {
  const { progress } = layout;
  const { game } = scene;
  const colors = rideColors(scene.theme);
  const spot = {
    ...ride.carrier,
    floor: ride.to.floor + (ride.kind === 'fall' ? Math.round(progress * 30) : 0),
  };
  const skyY = ropeSkyRow(art.carrier, { layout, offsetY });
  const look = {
    halo: scene.backdrop.zoneScenes?.halo ?? null,
    fx: scene.backdrop.zoneScenes?.fx ?? null,
    lit: true,
    bracing: ride.time <= ride.brace,
    progress,
    skyY,
    held: ropeHeld(skyY, offsetY),
    // only a deck that swings under a blow leans its ropes: the others go aside with them
    sway: ride.swings ? sway : 0,
    lowerAt,
    strain: Math.max(strainOf(ride), ride.boarders?.some(isOnRope) ? ROPE_TAKEN : 0),
    tick: game.tickCount,
    gusting: windState(game).phase === 'gusting',
  };
  drawCarrier(painter, { carrier: art.carrier, spot, look, colors });
  drawLastLight(painter, { ride, art, spot, tick: game.tickCount, colors });

  painter.context.save();
  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  drawUnderRiders(painter, { ride, art, colors });
  painter.context.restore();
}
