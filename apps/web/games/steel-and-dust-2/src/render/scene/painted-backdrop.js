import { VIEW_WIDTH } from '../../config.js';
import { loadCliff } from './backdrop-image.js';
import { loadZoneGrounds } from './zone-grounds.js';
import { loadZoneScenes } from './zone-scenes.js';
import { loadFlood } from './flood/flood-art.js';
import { loadRides } from '../ride/ride-art.js';
import { loadTileKits } from '../tiles/tile-kits.js';
import { loadTopples } from './topple-art.js';

const DIRECTORY = 'assets/backdrops/';

// a file that fails to load settles too, so a missing layer leaves the plain road in its place
// instead of holding the loading screen up forever
function watchLoad(piece, prepare = () => {}) {
  piece.image.onload = () => {
    prepare();
    Object.assign(piece, { ready: true, settled: true });
  };
  piece.image.onerror = () => {
    piece.settled = true;
  };
}

function loadLayer({ createImage, baseUrl }, folder, { name, parallax, once = false }) {
  const layer = { name, image: createImage(), parallax, once, ready: false, settled: false };
  watchLoad(layer);
  layer.image.src = `${baseUrl}${DIRECTORY}${folder}/${name}.png`;

  return layer;
}

// the road's body under its paving, laid level along the world's rows from the cross-section's row
// `from` down, and, where it is built of courses, their ends where a step or a breach cuts through
function loadDeep(loaders, folder, { from, faces = false }) {
  const deep = loadLayer(loaders, folder, { name: 'deep', parallax: 1 });

  return Object.assign(deep, {
    from,
    face: faces ? loadCliff(loaders, folder, 'face') : null,
    breach: faces ? loadCliff(loaders, folder, 'breach') : null,
  });
}

// a road over a lake paints its water from two strips: the surface behind the boats and the swell
// in front of them
function loadLake(loaders, folder, { laps = false }) {
  return {
    laps,
    water: loadLayer(loaders, folder, { name: 'lake', parallax: 1 }),
    front: loadLayer(loaders, folder, { name: 'lake-front', parallax: 1 }),
  };
}

// the image marks this same object ready when it loads, so the surface row goes onto it too; a
// road laid wholly from tile kits has no cross-section (`crossSection: false`)
function loadGround(loaders, spec) {
  if (spec.crossSection === false) {
    return null;
  }

  const ground = loadLayer(loaders, spec.folder, { name: 'ground', parallax: 1 });

  return Object.assign(ground, { top: spec.groundTop });
}

// what a road builds its rides between zones and its tiled ground from
function loadTileRoad(loaders, spec) {
  return {
    rides: loadRides(loaders, spec),
    tiles: loadTileKits(loaders, spec),
    fallingBlocks: spec.fallingBlocks ?? null,
    topples: loadTopples(loaders, spec),
  };
}

export function loadPaintedBackdrop(loaders, spec) {
  const ground = loadGround(loaders, spec);

  return {
    layers: spec.layers.map((layer) => loadLayer(loaders, spec.folder, layer)),
    fronts: (spec.fronts ?? []).map((layer) => loadLayer(loaders, spec.folder, layer)),
    ground,
    cliff: spec.cliff ? loadCliff(loaders, spec.folder) : null,
    canopy: spec.canopy ?? null,
    deep: spec.deep ? loadDeep(loaders, spec.folder, spec.deep) : null,
    lake: spec.lake ? loadLake(loaders, spec.folder, spec.lake) : null,
    moat: spec.moat ?? 'water',
    gully:
      spec.moat === 'gully'
        ? loadLayer(loaders, spec.folder, { name: 'gully', parallax: 1 })
        : null,
    zoneScenes: loadZoneScenes(loaders, spec),
    zoneGrounds: loadZoneGrounds(loaders, spec.folder, spec.zoneGrounds),
    ambient: spec.ambient,
    flood: loadFlood(loaders, spec),
    nestTree: spec.nestTree,
    fighterLight: spec.fighterLight ?? false,
    propsInLight: spec.propsInLight ?? false,
    ...loadTileRoad(loaders, spec),
  };
}

// a layer that has not loaded yet has no width to tile by, so it is skipped until it has; a `once`
// layer is a single painting at the start of the road (where the last mission's road comes in),
// left undrawn once it has scrolled out of sight
function drawLayer(context, layer, cameraX) {
  const width = layer.image.width;
  if (!layer.ready || width <= 0) {
    return;
  }

  const offset = cameraX * layer.parallax;
  if (layer.once) {
    if (offset < width) {
      context.drawImage(layer.image, Math.round(-offset), 0);
    }

    return;
  }

  const start = -(((offset % width) + width) % width);
  for (let x = start; x < VIEW_WIDTH; x += width) {
    context.drawImage(layer.image, Math.round(x), 0);
  }
}

// the back plate is far away, so screen shake moves only the nearer layers; a layer that drifts
// no faster than the plate (a moon on a layer of its own) is just as far and holds still with it
export function drawPaintedBackdrop(painter, setLayer, { backdrop, cameraX }) {
  const farthest = backdrop.layers[0]?.parallax;
  backdrop.layers.forEach((layer) => {
    setLayer(0, layer.parallax > farthest);
    drawLayer(painter.context, layer, cameraX);
  });
}

// a front layer hangs between the fight and the viewer, so it shakes with the world; a backdrop
// without one draws nothing here, which keeps the recorded frames of the other roads unchanged
export function drawPaintedFronts(painter, setLayer, { backdrop, cameraX }) {
  if (!backdrop.fronts?.length) {
    return;
  }

  setLayer(0, true);
  for (const layer of backdrop.fronts) {
    drawLayer(painter.context, layer, cameraX);
  }
}
