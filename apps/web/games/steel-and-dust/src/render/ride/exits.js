import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { floorAt } from '../../sim/stage/ride.js';
import { windState } from '../../sim/stage/wind.js';
import { bracesInZone, drawCarrier } from './carrier.js';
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

// and it hangs there in the wind: a whole pixel either way (`restSway`), its ropes with it
function restingLean({ carrier }, place, tick) {
  const { amount = 0, period = 1 } = (place.arrived && carrier.restSway) || {};

  return Math.round(amount * Math.sin((tick / period) * Math.PI * 2));
}

const lampOf = (place) => Boolean(place.lit || place.arrived);

// under a cover of its own (a `carrier` picture) the hole is already there as the floor braces
const holeOf = (art) =>
  art?.hole
    ? {
        picture: art.hole,
        rise: art.holeRise ?? 0,
        alone: Boolean(art.holeAlone),
        covered: Boolean(art.carrier.picture),
      }
    : null;

function drawCracks(painter, { art, place, spot, game, colors }) {
  const ride = place.breaking;
  if (!art?.cracked || place.arrived || (ride && ride.time >= ride.brace)) {
    return;
  }

  drawCrackedFloor(painter, { spot, tick: game.tickCount, colors, shaking: Boolean(ride) });
}

function drawBreaking(painter, { game, place, spot, art, colors, kit }) {
  const ride = place.breaking;
  drawBreakingFloor(painter, { spot, ride, kit, colors, hole: holeOf(art) });
  drawCracks(painter, { art, place, spot, game, colors });
  if (bracesInZone(art, ride)) {
    const look = { lit: true, bracing: true, progress: 0, skyY: 0, tick: game.tickCount };
    drawCarrier(painter, { carrier: art.carrier, spot, look, colors });
  }
}

function drawExit(painter, { game, exit, place, art, colors, kit, halo, fx }) {
  const floor = floorAt(game.terrain, place.x + exit.width / 2);
  const spot = { x: place.x, width: exit.width, floor };
  if (place.breaking) {
    drawBreaking(painter, { game, place, spot, art, colors, kit });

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
    const hung = { ...spot, x: spot.x + restingLean(art, place, game.tickCount) };
    drawCarrier(painter, { carrier: art.carrier, spot: hung, look, colors });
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
