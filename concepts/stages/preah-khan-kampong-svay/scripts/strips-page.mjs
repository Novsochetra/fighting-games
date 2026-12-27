// What `strips.mjs` runs in the game's own page. Each function is sent there as it is written, so none of
// them may use anything of this file but one another.

// the page's own, named here only so that lint knows them
const { window, document } = globalThis;

async function openRoad(missionIndex) {
  const { contentWindow } = document.getElementById('game');
  const load = (path) => contentWindow.eval(`import('/games/steel-and-dust-2/src/${path}.js')`);
  const paths = [
    ...['create-view', 'camera-transform', 'painter', 'render-frame', 'scene-loaded'].map(
      (name) => `render/${name}`,
    ),
    ...[
      'zone-scenes',
      'landings',
      'platforms',
      'pool-water',
      'lake-props',
      'road-props',
      'scene-palette',
      'props/index',
    ].map((name) => `render/scene/${name}`),
    ...[
      'tile-stretches',
      'laid-stretches',
      'tile-live',
      'tile-decks',
      'stretch-shading',
      'sheet-lap',
    ].map((name) => `render/tiles/${name}`),
    ...['ride/draw-ride', 'ride/ride-layout', 'ride/exits'].map((name) => `render/${name}`),
    'data/missions/props-layout',
  ];
  const { game, missionAt } = window.__shoot;
  const mission = missionAt(missionIndex);
  const view = contentWindow.__steelAndDust.view();
  const parts = Object.assign({}, ...(await Promise.all(paths.map(load))));
  const backdrop = view.backdrops[mission.theme];
  window.__road = { ...parts, page: contentWindow, game, mission, view, backdrop };
}

function sheet(width, height, key) {
  const canvas = window.__road.page.document.createElement('canvas');
  Object.assign(canvas, { width, height });
  const context = canvas.getContext('2d', { willReadFrequently: true });
  context.imageSmoothingEnabled = false;
  if (key) {
    context.fillStyle = key;
    context.fillRect(0, 0, width, height);
  }

  return { canvas, context };
}

const fileOf = (image) =>
  decodeURIComponent(new URL(image.src).pathname).split('/games/steel-and-dust-2/').pop();

// the cameras a hero can have in the zone, as columns of the world
function reachOf(index) {
  const { zones, length } = window.__road.mission;
  const [before, zone, after] = [zones[index - 1], zones[index], zones[index + 1]];
  const middle = (left, right) => Math.round((left.right + right.left) / 2);
  const first = before?.exit ? zone.left : before && middle(before, zone);
  const last = zone.exit ? zone.right : after && middle(zone, after);

  return { from: first ?? 0, to: last ?? length };
}

const STILL = {
  ...{ halo: null, fighters: [], bossAwake: false, flushAge: Infinity, startled: false },
  ...{ sprungAt: [], gusting: false, turned: false, daybreak: null },
};

function laidUnder(cameraX) {
  const road = window.__road;
  const { tiles } = road.backdrop;
  const shade = road.groundShade(road.scenePalette(road.mission.theme).ground);

  return road.tileStretches(road.mission, tiles, cameraX).map((stretch) => ({
    stretch,
    laid: road.laidStretch(tiles, road.game.terrain, { stretch, shade }),
  }));
}

// the ground and all that stands on it, without its lights, in the world's own columns
function drawBareRoad(painter, cameraX) {
  const { game, mission, view, backdrop, ...road } = window.__road;
  const { context } = painter;
  const tick = game.tickCount;
  for (const { stretch, laid } of laidUnder(cameraX)) {
    context.drawImage(laid.canvas, stretch.from, 0);
    road.lapUnder(context, { canvas: laid.canvas, height: laid.height, to: stretch.to });
    road.drawLive(context, { live: laid.live, look: { ...STILL, tick } });
  }

  const { terrain } = game;
  const { theme, shallows, landings } = mission;
  road.drawDecks(painter, { terrain, decks: backdrop.tiles.decks, cameraX, fighters: [] });
  road.drawLandings(painter, { landings, cameraX, sheets: view.lakeSheets, tick, halo: null });
  road.drawProps(painter, {
    cameraX,
    props: road.propsShown(mission, false),
    sheets: view.propSheets,
  });
  road.drawPlatforms(painter, { cameraX, terrain, sheets: view.platformSheets });
  road.drawPools(painter, { water: terrain.water, shallows, theme, cameraX, tick, ripples: false });
  road.drawExits(painter, { game, mission, backdrop: { ...backdrop, zoneScenes: null }, cameraX });
  road.drawLakeProps(painter, { game, sheets: view.lakeSheets, cameraX });
  road.drawRoadProps(painter, { game, view, backdrop, cameraX });
}

// a screen's middle columns at a time, as the drawers lay only what the camera sees
function groundStrip({ from, to, height, key }) {
  const { canvas, context } = sheet(to - from, height, key);
  const painter = window.__road.createPainter(context, window.__road.view.loaders.createCanvas);
  for (let left = from; left < to; left += 128) {
    context.save();
    context.setTransform(1, 0, 0, 1, -from, 0);
    context.beginPath();
    context.rect(left, 0, 128, height);
    context.clip();
    drawBareRoad(painter, left - 128);
    context.restore();
  }

  return canvas.toDataURL('image/png');
}

export { sheet, laidUnder, drawBareRoad, fileOf };

export const PAGE = [
  ...[openRoad, sheet, reachOf, laidUnder, drawBareRoad, groundStrip].map(String),
  `const fileOf = ${fileOf}`,
  `const STILL = { ...${JSON.stringify({ ...STILL, flushAge: null })}, flushAge: Infinity }`,
].join('\n');
