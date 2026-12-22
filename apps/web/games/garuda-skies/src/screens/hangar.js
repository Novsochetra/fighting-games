import { AIRCRAFT } from '../data/aircraft.js';
import { drawCard, drawMeter, drawPips, outline } from '../ui/cards.js';
import { heightOf, write, writeLines } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { drawSilhouette } from '../ui/silhouette.js';
import { heading } from '../ui/heading.js';
import { button, hints } from '../ui/widgets.js';

const PIPS = [
  ['speed', 'Speed'],
  ['turn', 'Turning'],
  ['hull', 'Hull'],
  ['boost', 'Boost'],
  ['reload', 'Reload'],
];
const DRAG_TURN = -0.05;

function drawStats(menu, { x, y, step }, { aircraft, before }) {
  PIPS.forEach(([id, label], i) => {
    const row = y + i * step;
    write(menu.pixels, label, { x, y: row, color: PAINT.mist });
    const ghost = before === aircraft ? 0 : before.pips[id];
    drawPips(menu.pixels, { x: x + 52, y: row, filled: aircraft.pips[id], ghost });
  });
}

export function drawJetCard(menu, app, { box, go }) {
  const { pixels, area } = menu;
  const aircraft = AIRCRAFT[app.settings.look];
  const inner = { x: box.x + 10, width: box.width - 20 };
  drawCard(pixels, box);
  outline(pixels, box, PAINT.slate);
  write(pixels, aircraft.name, { ...inner, y: box.y + 10, size: 3, color: PAINT.gold });
  const roleY = box.y + 10 + heightOf(3) + 5;
  write(pixels, aircraft.role, { ...inner, y: roleY, color: PAINT.orange });

  const height = area.isPhone ? 32 : 24;
  const goY = box.y + box.height - height - 9;
  let y = roleY + 14;
  if (!area.isPhone) {
    y += writeLines(pixels, aircraft.note, { ...inner, y, color: PAINT.bone }) + 5;
  }

  const before = AIRCRAFT[app.choices.lastLook] ?? aircraft;
  const step = Math.min(14, Math.floor((goY - y) / PIPS.length));
  drawStats(menu, { x: inner.x, y, step }, { aircraft, before });
  button(menu, { ...inner, y: goY, height, size: area.isPhone ? 1 : 2, align: 'center', ...go });
  if (go.share < 1) {
    drawMeter(pixels, { ...inner, y: goY - 6, height: 2, share: go.share, color: PAINT.teal });
  }
}

export function drawJetStrip(menu, app, { y, size }) {
  const { pixels, area } = menu;
  AIRCRAFT.forEach(({ id }, i) => {
    const isChosen = app.settings.look === i;
    const x = area.left + i * (size + 6);
    const spot = { id: `jet${i}`, x, y: isChosen ? y - 4 : y, width: size, height: size };
    menu.spot({
      ...spot,
      onFocus: () => app.choices.pickJet(i),
      onPress: () => app.choices.pickJet(i),
    });
    drawCard(pixels, { ...spot, line: isChosen ? PAINT.orange : PAINT.slate, grid: false });
    const color = isChosen ? PAINT.orange : PAINT.mist;
    const inner = size - 8;
    drawSilhouette(pixels, id, { x: x + 4, y: spot.y + 4, size: inner, color });
  });
}

export function takeOffButton(app, label, onPress) {
  const isReady = app.worlds.isReady(app.mapId());
  const share = isReady ? 1 : app.worlds.progress;
  const words = isReady ? label : `Loading ${Math.floor(share * 100)}%`;

  return { id: 'go', label: words, share, locked: !isReady, onPress };
}

function placesFor({ right, bottom, width, isPhone, isUpright }, top) {
  const base = bottom - (isPhone ? 0 : 16);
  const beside = isPhone ? 170 : 200;
  const wide = isUpright ? width : beside;
  const height = Math.min(base - top, isUpright ? 172 : 196);

  const room = isUpright ? width + 6 : width - wide - 40;
  const size = Math.min(46, Math.floor(room / AIRCRAFT.length) - 6);
  const foot = isUpright ? base - height - 12 : base;

  return {
    box: { x: right - wide, y: base - height, width: wide, height },
    strip: { y: foot - size, size },
  };
}

export const hangar = {
  focus: 'go',
  backdrop: 'hangar',

  draw(menu, app) {
    const { area } = menu;
    const top = heading(menu, 'Choose a jet', { onBack: () => app.go('map') });
    const { box, strip } = placesFor(area, top);
    drawJetCard(menu, app, {
      box,
      go: takeOffButton(app, 'Take off', () => app.flights.takeOff()),
    });

    drawJetStrip(menu, app, strip);

    menu.listen({
      back: () => app.go('map'),
      cycle: (by) => app.choices.stepJet(by),
      drag: (shift) => app.scenery.spin(shift * DRAG_TURN * 4),
      type: (key) => app.choices.pickByKey(key),
    });
    hints(menu, { cycle: 'Next jet', accept: 'Fly', back: 'Back' });
  },
};
