import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { floorAt } from '../../sim/stage/ride.js';
import { windState } from '../../sim/stage/wind.js';
import { drawBrokenFloor, feetOn } from './broken-floor.js';
import { bracesInZone, drawCarrier } from './carrier.js';
import { clearArrow } from './clear-arrow.js';
import { drawCrackedFloor } from './cracked-floor.js';
import { drawExitCue } from './exit-cue.js';
import { liftedOff } from './lifted-off.js';
import { drawBreakingFloor } from './fall.js';
import { drawSinking } from './raft-sinks.js';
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

// a lift that carries on is the next zone's from there: its own picture goes as it lands, and the
// next zone's never hangs there before it has come
function isElsewhere(stage, zones, index) {
  const ahead = stage.zoneIndex < index && zones[index - 1]?.exit?.carriesOn;
  const gone = stage.zoneIndex > index && zones[index].exit.carriesOn;

  return Boolean(ahead || gone);
}

// once it has set the heroes down its ropes end at the pulley it hangs from (`ropeTop`)
const restingSky = (art, place) => (place.arrived ? (art.carrier.ropeTop ?? 0) : 0);

// and it hangs there in the wind: a whole pixel either way (`restSway`), its ropes with it
function restingLean({ carrier }, place, tick) {
  const { amount = 0, period = 1 } = (place.arrived && carrier.restSway) || {};

  return Math.round(amount * Math.sin((tick / period) * Math.PI * 2));
}

// one whose flame `flickers` in its frames burns on where it stands: as it set out while it waits, and
// as it came down once it has arrived
const FLAME_TICKS = 7;
const LOOKS = 4;

function flameShare({ flickers, frames }, place, tick) {
  if (!flickers) {
    return 0;
  }

  const looks = place.arrived ? frames.slice(-LOOKS) : frames.slice(0, LOOKS);

  return looks[Math.floor(tick / FLAME_TICKS) % LOOKS].at;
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
        opens: art.holeOpens,
      }
    : null;

function drawCracks(painter, { art, place, spot, game, colors }) {
  const ride = place.breaking;
  if (!art?.cracked || place.arrived || (ride && ride.time >= ride.brace)) {
    return;
  }

  drawCrackedFloor(painter, { spot, tick: game.tickCount, colors, shaking: Boolean(ride) });
}

// a floor about to give, or giving under the heroes: in the zone's own stone, or in pieces of its own
function drawGiving(painter, { art, place, spot, game, kit, colors }) {
  const [ride, hole] = [place.breaking, holeOf(art)];
  if (art?.breaks) {
    const look = { lit: place.lit, tick: game.tickCount, colors };
    const feet = feetOn(game, { x: place.x, ride });
    drawBrokenFloor(painter, { breaks: art.breaks, hole, spot, ride, feet, look });

    return;
  }

  if (ride) {
    drawBreakingFloor(painter, { spot, ride, kit, colors, hole });
  }

  drawCracks(painter, { art, place, spot, game, colors });
  if (ride && bracesInZone(art, ride)) {
    const look = { lit: true, bracing: true, progress: 0, skyY: 0, tick: game.tickCount };
    drawCarrier(painter, { carrier: art.carrier, spot, look, colors });
  }
}

const spotOf = ({ game, exit, place }) => ({
  x: place.x,
  width: exit.width,
  floor: floorAt(game.terrain, place.x + exit.width / 2),
});

// one that goes down behind the heroes is drawn on its way, and then no more
const drawIfSinking = (painter, { game, exit, place, art, fx, decks }) =>
  Boolean(place.arrived) &&
  drawSinking(painter, { game, art, spot: spotOf({ game, exit, place }), fx, decks });

function drawExit(painter, { game, exit, place, rows, art, colors, kit, halo, fx }) {
  const spot = spotOf({ game, exit, place });
  drawGiving(painter, { art, place, spot, game, kit, colors });
  if (place.breaking) {
    return;
  }

  const { floor } = spot;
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
      arrived: place.arrived,
      progress: flameShare(art.carrier, place, game.tickCount),
      skyY: restingSky(art, place),
      held: restingSky(art, place) > 0,
      tick: game.tickCount,
      gusting,
      halo,
      fx,
    };
    const lean = restingLean(art, place, game.tickCount);
    const hung = { ...spot, x: spot.x + lean, floor: floor - rows };
    drawCarrier(painter, { carrier: art.carrier, spot: hung, look, colors });
  }

  if (place.lit) {
    const look = { tick: game.tickCount, colors, style: art?.cue, halo };
    drawExitCue(painter, { ...spot, ...look, ...clearArrow(game, spot) });
  }
}

const kitOf = (backdrop, exit) => {
  const kit = backdrop?.tiles?.kits[exit.kit];

  return kit?.ready ? kit.image : null;
};

const isInSight = ({ place, exit, rows, cameraX }) =>
  rows < VIEW_HEIGHT && place.x < cameraX + VIEW_WIDTH && place.x + exit.width > cameraX;

// every zone's lift or floor that gives way, on the road where it stands
export function drawExits(painter, { game, mission, backdrop, cameraX }) {
  const colors = rideColors(mission.theme);
  const halo = backdrop?.zoneScenes?.halo ?? null;
  const fx = backdrop?.zoneScenes?.fx ?? null;
  const decks = backdrop?.tiles?.decks;
  mission.zones.forEach((zone, index) => {
    const exit = zone.exit;
    const shown = exit && !isElsewhere(game.stage, mission.zones, index);
    const place = shown ? placeOf(game.stage, exit, index) : null;
    const rows = place ? liftedOff(game.stage, exit, index) : Infinity;
    if (isInSight({ place, exit, rows, cameraX })) {
      const art = backdrop?.rides?.[exit.art] ?? null;
      const kit = kitOf(backdrop, exit);
      const standing = { game, exit, place, rows, art, colors, kit, halo, fx };
      if (!drawIfSinking(painter, { ...standing, decks })) {
        drawExit(painter, standing);
      }
    }
  });
}
