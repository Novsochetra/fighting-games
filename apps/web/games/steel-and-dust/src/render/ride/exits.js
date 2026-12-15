import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { floorAt } from '../../sim/stage/ride.js';
import { windState } from '../../sim/stage/wind.js';
import { drawCarrier } from './carrier.js';
import { drawCrackedFloor } from './cracked-floor.js';
import { drawExitCue } from './exit-cue.js';
import { drawBreakingFloor } from './fall.js';
import { rideColors } from './ride-colors.js';
import { drawLiftOpening } from './seams.js';

// where a zone's carrier stands: at its exit until it leaves, and a lift at the top of its ride
// once it has carried the heroes up; while it rides it is drawn with them, and a floor that gives
// way is drawn breaking in the zone left behind
function placeOf(stage, exit, index) {
  if (stage.zoneIndex !== index) {
    const arrived = stage.zoneIndex > index && exit.kind === 'lift';
    if (stage.zoneIndex < index || arrived) {
      return { x: arrived ? exit.x + exit.shift : exit.x, lit: false, arrived };
    }

    return null;
  }

  if (stage.exit?.phase !== 'ride') {
    return { x: exit.x, lit: stage.exit?.phase === 'wait' };
  }

  return exit.kind === 'fall' ? { x: exit.x, breaking: stage.exit } : null;
}

// once it has set the heroes down its ropes end at the pulley it hangs from (`ropeTop`)
const restingSky = (art, place) => (place.arrived ? (art.carrier.ropeTop ?? 0) : 0);

const lampOf = (place) => Boolean(place.lit || place.arrived);

const holeOf = (art) =>
  art?.hole ? { picture: art.hole, rise: art.holeRise ?? 0, alone: Boolean(art.holeAlone) } : null;

function drawCracks(painter, { art, place, spot, game, colors }) {
  const ride = place.breaking;
  if (!art?.cracked || place.arrived || (ride && ride.time >= ride.brace)) {
    return;
  }

  drawCrackedFloor(painter, { spot, tick: game.tickCount, colors, shaking: Boolean(ride) });
}

function drawExit(painter, { game, exit, place, art, colors, kit, halo, fx }) {
  const floor = floorAt(game.terrain, place.x + exit.width / 2);
  const spot = { x: place.x, width: exit.width, floor };
  if (place.breaking) {
    drawBreakingFloor(painter, { spot, ride: place.breaking, kit, colors, hole: holeOf(art) });
    drawCracks(painter, { art, place, spot, game, colors });

    return;
  }

  drawCracks(painter, { art, place, spot, game, colors });

  if (place.arrived && exit.opening === true && !art?.openAir) {
    const deck = { x: place.x, width: exit.width };
    const opening = { kit, deck, top: floor, bottom: VIEW_HEIGHT, colors, art: art?.opening };
    drawLiftOpening(painter, opening);
  }

  if (art) {
    const gusting = windState(game).phase === 'gusting';
    const look = {
      lit: place.lit,
      lamp: lampOf(place),
      progress: 0,
      skyY: restingSky(art, place),
      tick: game.tickCount,
      gusting,
      halo,
      fx,
    };
    drawCarrier(painter, { carrier: art.carrier, spot, look, colors });
  }

  if (place.lit) {
    drawExitCue(painter, { ...spot, tick: game.tickCount, colors, style: art?.cue, halo });
  }
}

const kitOf = (backdrop, exit) => {
  const kit = backdrop?.tiles?.kits[exit.kit];

  return kit?.ready ? kit.image : null;
};

// every zone's lift or floor that gives way, on the road where it stands
export function drawExits(painter, { game, mission, backdrop, cameraX }) {
  const colors = rideColors(mission.theme);
  const halo = backdrop?.zoneScenes?.halo ?? null;
  const fx = backdrop?.zoneScenes?.fx ?? null;
  mission.zones.forEach((zone, index) => {
    const exit = zone.exit;
    const place = exit ? placeOf(game.stage, exit, index) : null;
    if (place && place.x < cameraX + VIEW_WIDTH && place.x + exit.width > cameraX) {
      const art = backdrop?.rides?.[exit.art] ?? null;
      drawExit(painter, { game, exit, place, art, colors, kit: kitOf(backdrop, exit), halo, fx });
    }
  });
}
