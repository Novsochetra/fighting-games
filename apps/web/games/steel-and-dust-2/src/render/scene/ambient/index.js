import { drawAsh } from './ash.js';
import { drawBats } from './bats.js';
import { drawBirds } from './birds.js';
import { drawBraziers } from './braziers.js';
import { drawCloudFlash } from './cloud-flash.js';
import { drawButterflies } from './butterflies.js';
import { drawDevil } from './devil.js';
import { DRY_AIR } from './dry-air.js';
import { drawDropRings } from './drop-rings.js';
import { drawEmbers } from './embers.js';
import { drawFireflies } from './fireflies.js';
import { drawFlames } from './flames.js';
import { drawGlints } from './glints.js';
import { drawGlow } from './glow.js';
import { drawGusts } from './gusts.js';
import { drawWindCurl } from './wind-curl.js';
import { drawLeaves } from './leaves.js';
import { drawLightning } from './lightning.js';
import { drawMirage } from './mirage.js';
import { drawMist } from './mist.js';
import { drawMotes } from './motes.js';
import { drawPennants } from './pennants.js';
import { drawPlume } from './plume.js';
import { drawPlumes } from './plumes.js';
import { drawSandDrift } from './sand-drift.js';
import { drawShafts } from './shafts.js';
import { drawShimmer } from './shimmer.js';
import { drawSmoke } from './smoke.js';
import { drawSplashes } from './splashes.js';
import { drawSparks } from './sparks.js';
import { drawSteam } from './steam.js';
import { drawSheen } from './sheen.js';
import { drawStrike } from './strike.js';
import { drawTrickle } from './trickle.js';
import { drawTumbleweeds } from './tumbleweeds.js';
import { drawVeil } from './veil.js';
import { drawVultures } from './vultures.js';
import { drawRain } from './rain.js';
import { drawFogTide } from './fog-tide.js';
import { drawRainSpan } from './rain-span.js';
import { drawRainSplashes } from './rain-splashes.js';
import { drawLampIntro } from './lamp-intro.js';
import { drawGhostLights } from './ghost-lights.js';
import { drawWaterStrip } from './water-strip.js';
import { drawLightSprites } from './light-sprites.js';
import { drawSteamPuffs } from './steam-puffs.js';
import { drawHideTell } from './hide-tell.js';
import { drawFogDevils } from './fog-devils.js';
import { drawLanternArcs } from './lantern-arcs.js';
import { drawConeMotes } from './cone-motes.js';
import { drawSteamWisps } from './steam-wisps.js';
import { drawPuddleRings } from './puddle-rings.js';
import { drawSeaStrip } from './sea-strip.js';
import { drawGlowSteps } from './glow-steps.js';
import { drawBeamSweep } from './beam-sweep.js';
import { drawSeaTrails } from './sea-trails.js';
import { drawPerchedFlock } from './perched-flock.js';
import { drawLoops } from './loops.js';
import { drawSwallows } from './swallows.js';
import { drawSwimmers } from './swimmers.js';
import { drawBoatMirrors } from './boat-mirrors.js';
import { drawNpIsland } from './np-island/index.js';
import { drawNpLife } from './np-life.js';
import { drawNpRefill } from './np-refill.js';
import { drawLakeLanes } from '../gallop/lake-lanes.js';

export { wrapX } from './motion.js';

const AMBIENT_EFFECTS = {
  mist: { draw: drawMist, color: 'mist' },
  birds: { draw: drawBirds, color: 'bird' },
  leaves: { draw: drawLeaves, color: 'leaves' },
  motes: { draw: drawMotes, color: 'mote' },
  shafts: { draw: drawShafts, color: 'shaft' },
  fireflies: { draw: drawFireflies, color: 'fireflies' },
  embers: { draw: drawEmbers, color: 'embers' },
  smoke: { draw: drawSmoke, color: 'smoke' },
  gusts: { draw: drawGusts, color: 'gusts' },
  windCurl: { draw: drawWindCurl, color: 'windCurl' },
  veil: { draw: drawVeil, color: 'veil' },
  plumes: { draw: drawPlumes, color: 'plume' },
  devil: { draw: drawDevil, color: 'devil' },
  vultures: { draw: drawVultures, color: 'vulture' },
  tumbleweeds: { draw: drawTumbleweeds, color: 'tumbleweed' },
  glow: { draw: drawGlow, color: 'furnace' },
  sparks: { draw: drawSparks, color: 'sparks' },
  plume: { draw: drawPlume, color: 'plume' },
  steam: { draw: drawSteam, color: 'steam' },
  shimmer: { draw: drawShimmer, color: 'shimmer' },
  ash: { draw: drawAsh, color: 'ash' },
  flames: { draw: drawFlames, color: 'flame' },
  lightning: { draw: drawLightning, color: 'lightning' },
  pennants: { draw: drawPennants, color: 'pennant' },
  mirage: { draw: drawMirage, color: 'mirage' },
  braziers: { draw: drawBraziers, color: 'flame' },
  trickle: { draw: drawTrickle, color: 'trickle' },
  bats: { draw: drawBats, color: 'bat' },
  sandDrift: { draw: drawSandDrift, color: 'sandDrift' },
  glints: { draw: drawGlints, color: 'glints' },
  butterflies: { draw: drawButterflies, color: 'butterflies' },
  rain: { draw: drawRain, color: 'rain' },
  strike: { draw: drawStrike, color: 'strike' },
  sheen: { draw: drawSheen, color: 'rain' },
  splashes: { draw: drawSplashes, color: 'rain' },
  cloudFlash: { draw: drawCloudFlash, color: 'strike' },
  fogTide: { draw: drawFogTide, color: 'fogTide' },
  rainSpan: { draw: drawRainSpan, color: 'rain' },
  rainSplashes: { draw: drawRainSplashes, color: 'rain' },
  lampIntro: { draw: drawLampIntro, color: 'lamps' },
  ghostLights: { draw: drawGhostLights, color: 'ghostLights' },
  waterStrip: { draw: drawWaterStrip, color: 'cisternWater' },
  lightSprites: { draw: drawLightSprites, color: 'shaft' },
  steamPuffs: { draw: drawSteamPuffs, color: 'steam' },
  hideTell: { draw: drawHideTell, color: 'bird' },
  fogDevils: { draw: drawFogDevils, color: 'steam' },
  lanternArcs: { draw: drawLanternArcs, color: 'lamps' },
  coneMotes: { draw: drawConeMotes, color: 'mote' },
  steamWisps: { draw: drawSteamWisps, color: 'steam' },
  puddleRings: { draw: drawPuddleRings, color: 'glints' },
  seaStrip: { draw: drawSeaStrip, color: 'seaGlow' },
  glowSteps: { draw: drawGlowSteps, color: 'seaGlow' },
  beamSweep: { draw: drawBeamSweep, color: 'seaGlow' },
  seaTrails: { draw: drawSeaTrails, color: 'seaGlow' },
  perchedFlock: { draw: drawPerchedFlock, color: 'bird' },
  ...DRY_AIR,
  loops: { draw: drawLoops, color: null },
  swimmers: { draw: drawSwimmers, color: 'glints' },
  swallows: { draw: drawSwallows, color: null },
  dropRings: { draw: drawDropRings, color: 'rain' },
  boatMirrors: { draw: drawBoatMirrors, color: 'glints' },
  npIsland: { draw: drawNpIsland, color: 'cisternWater' },
  npLife: { draw: drawNpLife, color: null },
  npRefill: { draw: drawNpRefill, color: null },
  lakeLanes: { draw: drawLakeLanes, color: null },
};

const hasColor = ({ color }, colors) => color === null || Boolean(colors?.[color]);

// an unknown kind or a forest without the effect's color is skipped rather than breaking the frame,
// while pictures bring their own (`color: null`);
// an effect may take another of its road's colors (`color`: falling fluff as leaves), and may read
// the fight it hangs over (`game`, absent on the title) and its road's painted light (`sprites`)
export function drawAmbientEffect(painter, air) {
  const ambient = AMBIENT_EFFECTS[air.effect.kind];
  const own = air.effect.color;
  const colors = own ? { ...air.colors, [ambient?.color]: air.colors?.[own] } : air.colors;
  if (ambient && hasColor(ambient, colors)) {
    ambient.draw(painter, { ...air, colors });
  }
}

export function drawAmbient(painter, { effects, plane, ...air }) {
  for (const effect of effects ?? []) {
    if (effect.plane === plane) {
      drawAmbientEffect(painter, { game: null, ...air, effect });
    }
  }
}
