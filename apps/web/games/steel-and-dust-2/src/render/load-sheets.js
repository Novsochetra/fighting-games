import { ROAD_SHEETS } from '../data/road-sheets.js';

export function requestSheet(sheets, name) {
  if (sheets.images[name]) {
    return;
  }

  const image = sheets.loaders.createImage();
  // a sheet let go before it came in is not marked as in when it does
  const settle = (ready) => () => {
    if (sheets.images[name] === image) {
      sheets.settled[name] = true;
      sheets.ready[name] = ready;
    }
  };
  image.onload = settle(true);
  image.onerror = settle(false);
  sheets.images[name] = image;
  image.src = `${sheets.loaders.baseUrl}${sheets.files[name]}`;
}

export function releaseSheet(sheets, name) {
  delete sheets.images[name];
  delete sheets.ready[name];
  delete sheets.settled[name];
}

// every sheet of a kind (`files`: its path by its name) but those one road alone draws, which come with
// that road (road-sheets.js)
export function loadSheets(loaders, files) {
  const sheets = { images: {}, ready: {}, settled: {}, files, loaders };
  const ofOneRoad = new Set(Object.values(ROAD_SHEETS).flat());

  Object.keys(files)
    .filter((name) => !ofOneRoad.has(name))
    .forEach((name) => requestSheet(sheets, name));

  return sheets;
}

export function filesIn(directory, sprites) {
  const files = Object.entries(sprites).map(([name, { file = `${name}.png` }]) => [
    name,
    `${directory}${file}`,
  ]);

  return Object.fromEntries(files);
}
