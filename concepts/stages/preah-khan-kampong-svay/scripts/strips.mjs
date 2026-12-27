// The road of the real game as long strips, a pixel to a world pixel. The dev server must run.
//
//   node strips.mjs whole [--mission 24] [--port 9065] --out <folder>
//   node strips.mjs wall --out <folder>        one zone, by its scene's name
//
// For each zone (`road`, `baray`, `wall`, ...) it writes:
//   <zone>-ground.png        the ground with its dressing, decks, doors and jars on flat magenta, column 0 being world
//                            x `from` of the json; a zone that falls away keeps the rows under the screen too
//   <zone>-front-<name>.png  each front strip alone, in its own pixels; <zone>-layer-<name>.png every layer behind
//   <zone>-all-<0..3>.png    whole screens side by side, camera steps of 384, each set 96 further on: no light, no air
//   <zone>-seen-<0..3>.png   the same screens as a player sees them, without the fighters and the words
//   <zone>.json              where every strip, screen, layer and piece of dressing stands (`pk_faults.py` reads it)
//   fall-all.png             the ride down out of a zone, one picture from its screen to the next one's
//   fall-seen.png            the same ride as a player sees it, a screen every 90 rows, side by side
import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { begin } from './shoot-begin.mjs';
import { problems, run, stop } from './shoot-chrome.mjs';
import { flag, mode } from './shoot-options.mjs';
import { save } from './shoot-save.mjs';
import { FALL_PAGE } from './strips-fall.mjs';
import { PIECES_PAGE } from './strips-pieces.mjs';
import { SCREENS_PAGE } from './strips-screens.mjs';

const KEY = '#ff00ff';
const SETS = [0, 96, 192, 288];
const MARGIN = 96;
const SCREEN = { width: 384, height: 216 };
const out = flag('out', 'strips');

const call = (name, ...args) =>
  run(
    `${SCREENS_PAGE}\n${PIECES_PAGE}\n${FALL_PAGE}\nreturn ${name}(${args.map((arg) => JSON.stringify(arg)).join(', ')});`,
  );

function camerasOf({ from, to }, shift) {
  const last = to - SCREEN.width;
  const count = Math.ceil((last - from - shift) / SCREEN.width) + 1;

  return Array.from({ length: Math.max(1, count) }, (_, i) =>
    Math.max(from, Math.min(last, from + shift + i * SCREEN.width)),
  );
}

async function takeScreens(name, { index, reach }) {
  const sets = [];
  for (const [i, shift] of SETS.entries()) {
    const cameras = camerasOf(reach, shift);
    const { places, plain, seen } = await call('screensStrip', { cameras, index });
    save(`${name}-all-${i}`, plain);
    save(`${name}-seen-${i}`, seen);
    sets.push({ cameras, places });
  }

  return sets;
}

async function takeLayers(name, index) {
  const layers =
    await run(`${SCREENS_PAGE}\nreturn layersOf(${index}).map(({ layer, plane, name }) =>
    ({ name, plane, file: fileOf(layer.image), parallax: layer.parallax, once: Boolean(layer.once) }));`);

  for (const layer of layers) {
    layer.strip = `${name}-${layer.plane === 'front' ? 'front' : 'layer'}-${layer.name}`;
    save(layer.strip, await call('layerStrip', { index, name: layer.name, key: KEY }));
  }

  return layers;
}

async function takeZone(mission, zone) {
  const name = zone.scene;
  await run(
    `const s = window.__shoot; s.seekAlong(s.game, s.missionAt(${mission}), ${zone.start + 60}); s.ticks(4, true);`,
  );

  const reach = await call('reachOf', zone.i);
  const ground = {
    from: Math.max(0, reach.from - MARGIN),
    to: Math.min(zone.length, reach.to + MARGIN),
    height: zone.exit === 'fall' ? 3 * SCREEN.height : SCREEN.height,
  };
  save(`${name}-ground`, await call('groundStrip', { ...ground, key: KEY }));

  const layers = await takeLayers(name, zone.i);
  const screens = await takeScreens(name, { index: zone.i, reach });
  const pieces = await call('piecesOf', ground);
  writeFileSync(
    join(out, `${name}.json`),
    JSON.stringify({ name, ...zone, reach, ground, layers, screens, pieces }),
  );
  console.log(name, JSON.stringify(reach), `${layers.length} layers, ${pieces.length} pieces`);

  if (zone.exit === 'fall') {
    save('fall-all', await call('fallStrip', { mission, zone: zone.i }));
    save('fall-seen', await call('fallScreens', { mission, zone: zone.i, step: 90 }));
  }
}

try {
  const mission = Number(flag('mission', 24));
  const road = await begin(mission);
  await call('openRoad', mission);
  const scenes = await run('return window.__road.mission.zones.map(({ scene }) => scene);');
  const zones = road.zones.map((zone) => ({ ...zone, scene: scenes[zone.i], length: road.length }));
  for (const zone of zones.filter(({ scene }) => mode === 'whole' || mode === scene)) {
    await takeZone(mission, zone);
  }

  if (problems.length) {
    console.log('PROBLEMS', [...new Set(problems)].slice(0, 20).join('\n'));
  }

  stop(0);
} catch (error) {
  console.error(error, problems);
  stop(1);
}
