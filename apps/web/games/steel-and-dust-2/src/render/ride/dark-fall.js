import { VIEW_HEIGHT } from '../../config.js';
import { riderDrift, riderFloor } from '../../sim/stage/ride-motion.js';
import { batSheet, drawFlight } from './bat-flights.js';
import { drawBreakout, drawRing, drawSlits } from './fall-light.js';
import { drawPieces } from './falling-pieces.js';
import { drawWind } from './passing-weight.js';
import { rideColors } from './ride-colors.js';

// what goes down with them, behind and before, and the bats that start up past them
const BEHIND = { first: 0, count: 26, wide: 58, loose: 96 };
const BEFORE = { first: 40, count: 11, wide: 96, loose: 80 };
const FAR_BATS = { count: 36, rows: [3, 5], wide: 62, weave: 12, paces: [4.4, 7], rush: 40 };
const NEAR_BATS = { count: 20, rows: [0, 2], wide: 70, weave: 16, paces: [5, 8.4], rush: 44 };
const FRONT_BATS = { count: 9, rows: [0, 2], wide: 150, weave: 22, paces: [7, 10], rush: 44 };

export function fallOf({ ride, layout }) {
  return {
    elapsed: ride.time - ride.brace,
    middle: ride.carrier.x + ride.carrier.width / 2 - ride.to.cameraX + riderDrift(ride),
    floor: riderFloor(ride),
    // the row the zone ahead begins on, under which there is no more way down
    end: VIEW_HEIGHT - layout.scroll + layout.shaftHeight,
  };
}

// the fall through the bats' dark: light between the planks, then boards and stones going down with
// the heroes at speeds of their own, the bats they startle, and one ring of light that grows
export function drawDarkFall(painter, { scene, ride, layout, show, plane }) {
  const { context } = painter;
  const sprites = scene.backdrop.zoneScenes?.fx ?? {};
  const fall = fallOf({ ride, layout });
  const colors = rideColors(scene.theme);
  if (fall.elapsed < 0) {
    if (plane === 'near') {
      drawSlits(painter, sprites[show.slits], { ride, ...fall, colors });
    }

    return;
  }

  const sheets = { boards: sprites['ride-boards'], stones: sprites['ride-stones'] };
  const bats = batSheet(scene, 'ride-bats', 44);
  const [first, last] = show.bats;
  const rise = {
    elapsed: fall.elapsed - first,
    until: last - first,
    middle: fall.middle,
    rim: -999,
  };
  if (plane === 'far') {
    drawRing(context, { ring: show.ring, glow: show.glow, sprites, fall });
    drawFlight(context, bats, { flight: FAR_BATS, rise });
    drawPieces(context, { ...fall, sheets, bout: BEHIND });
    drawFlight(context, bats, { flight: NEAR_BATS, rise });

    return;
  }

  drawPieces(context, { ...fall, sheets, bout: BEFORE });
  drawFlight(context, bats, { flight: FRONT_BATS, rise });
  const until = ride.length - ride.brace - 16;
  drawWind(painter, { elapsed: fall.elapsed, until, colors });
  drawBreakout(painter, { flash: show.flash, end: fall.end, colors });
}
