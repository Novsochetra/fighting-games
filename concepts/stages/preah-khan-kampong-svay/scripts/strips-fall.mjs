// The ride down out of a zone as one tall strip, sent to the game's page by `strips.mjs`.
import { sheet } from './strips-page.mjs';
import { drawSeen } from './strips-screens.mjs';

const { window } = globalThis;

// the ride's clock at which the picture has scrolled so many rows: it gathers speed and slows, so it is felt for
function clockAt(ride, art, rows) {
  const { rideLayout } = window.__road;
  let [low, high] = [ride.brace, ride.length];
  for (let i = 0; i < 40; i++) {
    const time = (low + high) / 2;
    if (rideLayout({ ...ride, time }, art).scroll < rows) {
      low = time;
    } else {
      high = time;
    }
  }

  return high;
}

function plainRide(painter) {
  const { game, mission, view, backdrop, drawRide } = window.__road;
  const { art } = game.stage.exit;
  const own = backdrop.rides[art];
  const shaft = { ...own.shaft, layers: own.shaft.layers.filter(({ bursts }) => !bursts) };
  const breaks = { ...own.breaks, stones: null, burst: null };
  const bare = { ...own, shaft, breaks, ambient: [], carryFronts: null, wash: 0 };
  const zoneScenes = { ...backdrop.zoneScenes, halo: null };
  const still = { ...backdrop, zoneScenes, rides: { ...backdrop.rides, [art]: bare } };
  drawRide(painter, {
    view,
    scene: { game, mission, backdrop: still, theme: mission.theme, cameraX: 0 },
  });

  return painter.context.canvas;
}

// a band of the screen's middle rows at every so many rows of the fall, the first and the last to the screen's edge
function bandOf(scroll, { travel, band }) {
  const top = scroll === 0 ? 0 : 96;
  const bottom = scroll === travel ? 216 : 96 + band;

  return { top, rows: bottom - top };
}

function openRide({ mission, zone }) {
  const { seekRide, missionAt } = window.__shoot;
  const { game, backdrop, rideLayout } = window.__road;
  seekRide(game, missionAt(mission), { zone, share: 0.5 });
  game.fighters = [];
  const ride = game.stage.exit;
  const art = backdrop.rides[ride.art];

  return { ride, art, travel: rideLayout(ride, art).travel };
}

// what falls with him keeps to the screen and would smear down the strip, so only the walls are in it
function fallStrip(spot) {
  const { view, createPainter } = window.__road;
  const { ride, art, travel } = openRide(spot);
  const strip = sheet(384, travel + 216, null);
  const screen = sheet(768, 432, null);
  const painter = createPainter(screen.context, view.loaders.createCanvas);
  const band = 12;
  for (let scroll = 0; scroll <= travel; scroll += band) {
    ride.time = clockAt(ride, art, scroll);
    const { top, rows } = bandOf(scroll, { travel, band });
    strip.context.drawImage(
      plainRide(painter),
      0,
      top * 2,
      768,
      rows * 2,
      0,
      scroll + top,
      384,
      rows,
    );
  }

  return strip.canvas.toDataURL('image/png');
}

function fallScreens({ step, ...spot }) {
  const { ride, art, travel } = openRide(spot);
  const count = Math.floor(travel / step) + 1;
  const strip = sheet(384 * count, 216, null);
  for (let i = 0; i < count; i++) {
    ride.time = clockAt(ride, art, i * step);
    strip.context.drawImage(drawSeen(ride.from.cameraX), i * 384, 0, 384, 216);
  }

  return strip.canvas.toDataURL('image/png');
}

export const FALL_PAGE = [clockAt, plainRide, bandOf, openRide, fallStrip, fallScreens]
  .map(String)
  .join('\n');
