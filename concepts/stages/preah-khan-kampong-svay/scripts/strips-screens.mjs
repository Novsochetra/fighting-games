// The whole screens, the layers and the list of pieces `strips.mjs` takes in the game's page, sent there with
// the functions of `strips-page.mjs`, which these stand on.
import { PAGE, drawBareRoad, sheet } from './strips-page.mjs';

const { window } = globalThis;

// every picture as it is laid, on whatever canvas: its left and top, its size there and where in its sheet it is cut from
function watchPictures(draw) {
  const { prototype } = window.__road.page.CanvasRenderingContext2D;
  const { drawImage } = prototype;
  const laid = [];
  prototype.drawImage = function (image, ...at) {
    if (image.src) {
      const part = at.length > 4 ? at.slice(0, 4) : [0, 0, image.width, image.height];
      const [x, y, width = image.width, height = image.height] = at.length > 4 ? at.slice(4) : at;
      laid.push({ image, x, y, width, height, sheetX: part[0], sheetY: part[1], part });
    }

    drawImage.call(this, image, ...at);
  };

  try {
    draw();
  } finally {
    prototype.drawImage = drawImage;
  }

  return laid;
}

function layersOf(index) {
  const { mission, backdrop } = window.__road;
  const scene = backdrop.zoneScenes.byName[mission.zones[index].scene];
  const plates = [scene.plate, ...(scene.later ?? [])].filter(Boolean);
  const entry = (plane) => (layer) => ({ layer, plane, name: layer.name.split('/').pop() });

  return [
    ...plates.map(entry('plate')),
    ...scene.layers.map(entry('back')),
    ...scene.fronts.map(entry('front')),
  ];
}

// the layers, the road and what hangs before it, with no light, air, grade, fighter or word; gives back each layer's places
function drawPlain(painter, cameraX, names) {
  const { game, mission, backdrop, ...road } = window.__road;
  const setLayer = road.createCameraTransform(painter.context, game);
  const scene = { game, mission, backdrop, theme: mission.theme, cameraX };
  const drawPlane = (plane) => road.drawZoneScenes(painter, setLayer, scene, plane);

  const behind = watchPictures(() => drawPlane('back'));
  setLayer(-cameraX, true);
  drawBareRoad(painter, cameraX);
  const before = watchPictures(() => drawPlane('front'));

  const places = {};
  for (const { image, x, y, sheetX, sheetY } of [...behind, ...before]) {
    const name = names.get(image);
    if (name) {
      places[name] = [...(places[name] ?? []), [x - sheetX, y - sheetY]];
    }
  }

  return places;
}

function stillCamera(cameraX) {
  const { camera } = window.__road.game;
  Object.assign(camera, { x: cameraX, shakeTime: 0, kickX: 0, kickY: 0 });
  camera.zoom.time = 0;
}

// as a player sees it, but for the fighters and the words
function drawSeen(cameraX) {
  const { game, view, renderFrame } = window.__road;
  const kept = { fighters: game.fighters, mode: game.mode };
  Object.assign(game, { fighters: [], mode: 'clear', hurtFlash: 0 });
  stillCamera(cameraX);
  renderFrame(game, view);
  Object.assign(game, kept);

  return view.painter.context.canvas;
}

function screensStrip({ cameras, index }) {
  const road = window.__road;
  const names = new Map(layersOf(index).map(({ layer, name }) => [layer.image, name]));
  const [plain, seen] = [0, 1].map(() => sheet(cameras.length * 384, 216, null));
  const screen = sheet(768, 432, null);
  const painter = road.createPainter(screen.context, road.view.loaders.createCanvas);
  const places = cameras.map((cameraX, i) => {
    stillCamera(cameraX);
    const found = drawPlain(painter, cameraX, names);
    plain.context.drawImage(screen.canvas, i * 384, 0, 384, 216);
    seen.context.drawImage(drawSeen(cameraX), i * 384, 0, 384, 216);

    return found;
  });

  return {
    places,
    plain: plain.canvas.toDataURL('image/png'),
    seen: seen.canvas.toDataURL('image/png'),
  };
}

// two copies where a layer goes on in copies, so the line they meet on is in it
function layerStrip({ index, name, key }) {
  const { layer } = layersOf(index).find((each) => each.name === name);
  const { width, height } = layer.image;
  const copies = layer.once || layer.parallax === 0 ? 1 : 2;
  const { canvas, context } = sheet(width * copies, height, key);
  for (let i = 0; i < copies; i++) {
    context.drawImage(layer.image, i * width, 0);
  }

  return canvas.toDataURL('image/png');
}

export { drawSeen, watchPictures };

export const SCREENS_PAGE = [
  PAGE,
  ...[watchPictures, layersOf, drawPlain, stillCamera, drawSeen, screensStrip, layerStrip].map(
    String,
  ),
].join('\n');
