import { ordinal, standingsOf } from '../sim/standings.js';
import { drawCard } from '../ui/cards.js';
import { heightOf, write, writeRamp } from '../ui/lettering.js';
import { PAINT, withOpacity } from '../ui/paint.js';
import { drawSilhouette } from '../ui/silhouette.js';
import { button, hints } from '../ui/widgets.js';

const ROW_SECONDS = 0.13;

function drawRow(pixels, box, { seat, place, isYou }) {
  const { x, y, width, height } = box;
  const line = isYou ? PAINT.orange : PAINT.slate;
  drawCard(pixels, { ...box, line, grid: false });
  const middle = y + Math.floor(height / 2) - 3;
  const color = isYou ? PAINT.orange : PAINT.bone;
  write(pixels, ordinal(place), {
    x: x + 8,
    y: middle,
    color: place === 1 ? PAINT.gold : PAINT.mist,
  });
  const size = height - 4;
  drawSilhouette(pixels, seat.aircraft.id, { x: x + 34, y: y + 2, size, color });
  write(pixels, seat.name, { x: x + 40 + size, y: middle, color });
  write(pixels, seat.points, { x: x + width - 62, y: middle, align: 'right', color: PAINT.gold });
  write(pixels, seat.downs, { x: x + width - 14, y: middle, align: 'right', color: PAINT.mist });
}

function drawTable(menu, { match, you }, { x, y, width }) {
  const { pixels, area } = menu;
  const height = area.isPhone ? 17 : 20;
  const labels = { y: y - 10, align: 'right', color: PAINT.bone, edge: PAINT.ink };
  write(pixels, 'Hits', { ...labels, x: x + width - 56 });
  write(pixels, 'Lost', { ...labels, x: x + width - 8 });

  standingsOf(match.seats).forEach((seat, i) => {
    const since = menu.time - menu.enteredAt - 0.25 - i * ROW_SECONDS;
    if (since > 0) {
      const slide = Math.round(Math.max(0, 1 - since * 9) * 30);
      const box = { x: x + slide, y: y + i * (height + 3), width, height };
      drawRow(pixels, box, { seat, place: i + 1, isYou: seat === you });
    }
  });
}

const headline = ({ match, you, seatOf }) => {
  if (match.winner === you.id) {
    return 'You rule the sky';
  }

  return match.winner ? `${seatOf(match.winner).name} wins` : 'Nobody wins';
};

function waitWords({ room }) {
  if (!room?.now?.nextAt) {
    return null;
  }

  const left = Math.max(0, Math.ceil((room.now.nextAt - room.clock.now()) / 1000));

  return `Next match in ${left}`;
}

function drawButtons(menu, app, y) {
  const { pixels, area } = menu;
  const height = area.isPhone ? 32 : 24;
  const wait = waitWords(app);
  const isWaiting = Boolean(app.room) && !app.room.isMaker();
  const width = Math.min(130, Math.floor(area.width / 2) - 7);
  const box = { y, width, height, align: 'center' };

  if (wait || isWaiting) {
    const words = wait ?? 'Waiting for the room maker';
    const place = area.isUpright
      ? { x: area.middle, y: y - 16, align: 'center' }
      : { x: area.middle - 7, y: y + Math.floor(height / 2) - 3, align: 'right' };
    write(pixels, words, { ...place, color: PAINT.gold, edge: PAINT.ink });
  } else {
    const label = app.room ? 'Back to the room' : 'Fly again';
    const onPress = () => app.flights.again();
    button(menu, { ...box, id: 'again', x: area.middle - 7 - width, label, onPress });
  }

  const quit = { ...box, id: 'quit', x: area.middle + 7, label: 'Menu', cue: 'back' };
  button(menu, { ...quit, onPress: () => app.flights.quit() });
}

export const results = {
  focus: (app) => (app.room && !app.room.isMaker() ? 'quit' : 'again'),
  backdrop: 'flight',

  draw(menu, app) {
    const flight = app.flights.now;
    if (!flight) {
      return;
    }

    const { pixels, area } = menu;
    pixels.box([0, 0, pixels.width, pixels.height], withOpacity(PAINT.ink, 0.5));
    const size = area.isPhone ? 2 : 3;
    const title = { x: area.middle, y: area.top + 4, size, align: 'center' };
    const words = headline(flight);
    write(pixels, words, { ...title, color: PAINT.ink, edge: PAINT.ink, edgeSize: 2 });
    writeRamp(pixels, words, { ...title, colors: [PAINT.bone, PAINT.gold, PAINT.orange] });

    const width = Math.min(340, area.width);
    const top = title.y + heightOf(size) + 20;
    drawTable(menu, flight, { x: Math.round(area.middle - width / 2), y: top, width });
    drawButtons(menu, app, area.bottom - (area.isPhone ? 32 : 44));
    menu.listen({ back: () => app.flights.quit() });
    hints(menu, { accept: 'Choose', back: 'Menu' });
  },
};
