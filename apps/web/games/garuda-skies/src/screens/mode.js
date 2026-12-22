import { fillCut } from '../ui/cards.js';
import { write, writeLines } from '../ui/lettering.js';
import { PAINT, withOpacity } from '../ui/paint.js';
import { drawSilhouette } from '../ui/silhouette.js';
import { heading } from '../ui/heading.js';
import { button, drawBackplate, hints } from '../ui/widgets.js';

const TICKETS = [
  {
    id: 'dogfight',
    name: 'Dogfight',
    stub: 'Offline',
    note: 'You against bots. First to ten wins.',
    tone: PAINT.orange,
    jets: [
      { id: 'hanuman', x: 0.3, y: 0.62, size: 40, tone: 'mine' },
      { id: 'naga', x: 0.66, y: 0.3, size: 26, tone: 'foe', flip: true },
      { id: 'rahu', x: 0.86, y: 0.6, size: 22, tone: 'foe', flip: true },
    ],
  },
  {
    id: 'online',
    name: 'Online',
    note: 'Fly against people. Bots fill the free seats.',
    tone: PAINT.teal,
    jets: [
      { id: 'garuda', x: 0.22, y: 0.4, size: 32, tone: 'mine' },
      { id: 'hongsa', x: 0.5, y: 0.62, size: 32, tone: 'ally' },
      { id: 'naga', x: 0.78, y: 0.4, size: 32, tone: 'gold' },
    ],
  },
  {
    id: 'free',
    name: 'Free flight',
    stub: 'Offline',
    note: 'No rivals and no clock. Only the sky.',
    tone: PAINT.gold,
    jets: [{ id: 'hongsa', x: 0.5, y: 0.5, size: 48, tone: 'mine' }],
  },
];

const GAP = 10;
const TALLEST = 176;
const TONES = { mine: PAINT.orange, foe: PAINT.red, ally: PAINT.teal, gold: PAINT.gold };

function drawArt(pixels, ticket, { x, y, width, height }) {
  fillCut(pixels, { x: x + 3, y: y + 3, width: width - 6, height: height - 3 }, PAINT.navy);
  for (let row = 8; row < height; row += 9) {
    for (let column = 6 + (row % 2) * 4; column < width - 10; column += 9) {
      pixels.dot(x + column, y + row, PAINT.dusk);
    }
  }

  for (const jet of ticket.jets) {
    const size = Math.min(jet.size, height - 8);
    const left = Math.round(x + width * jet.x - size / 2);
    const top = Math.round(y + height * jet.y - size / 2);
    drawSilhouette(pixels, jet.id, { ...jet, x: left + 2, y: top + 3, size, color: PAINT.ink });
    drawSilhouette(pixels, jet.id, { ...jet, x: left, y: top, size, color: TONES[jet.tone] });
  }
}

function drawPerforation(pixels, { x, y, width }, color) {
  for (let column = 4; column < width - 4; column += 5) {
    pixels.run(x + column, y, 3, color);
  }
}

function drawTicket(menu, ticket, { box, artShare, stub, onPress }) {
  const { pixels } = menu;
  const spot = { id: ticket.id, ...box, onPress };
  const state = menu.spot(spot);
  const plate = drawBackplate(menu, spot, { ...state, tone: ticket.tone });
  const art = { ...plate, height: Math.round(box.height * artShare) };
  drawArt(pixels, ticket, art);

  const color = state.isFocused ? PAINT.ink : PAINT.bone;
  const left = plate.x + 9;
  const top = plate.y + art.height + 8;
  write(pixels, ticket.name, { x: left, y: top, size: 2, color });
  const note = { x: left, y: top + 20, width: box.width - 18, gap: 3 };
  writeLines(pixels, ticket.note, { ...note, color: state.isFocused ? PAINT.ink : PAINT.mist });

  const line = plate.y + box.height - 17;
  drawPerforation(pixels, { ...plate, y: line }, withOpacity(PAINT.ink, 0.7));
  write(pixels, stub, { x: left, y: line + 6, color });
}

function ticketBoxes(area, { top, room }) {
  const count = TICKETS.length;
  const [columns, rows] = area.isUpright ? [1, count] : [count, 1];
  const width = Math.floor((area.width - GAP * (columns - 1)) / columns);
  const height = Math.min(Math.floor((room - GAP * (rows - 1)) / rows), TALLEST);
  const y = top + Math.floor((room - (height + GAP) * rows + GAP) / 2);

  return TICKETS.map((_, i) => ({
    x: area.left + (i % columns) * (width + GAP),
    y: y + Math.floor(i / columns) * (height + GAP),
    width,
    height,
  }));
}

function drawSmallButtons(menu, app, { y, height }) {
  const { area } = menu;
  const width = Math.min(120, Math.floor((area.width - 16) / 3));
  const box = { y, width, height };
  const next = area.left + width + 8;
  const goTo = (name) => () => app.go(name);
  button(menu, { ...box, id: 'help', x: area.left, label: 'How to fly', onPress: goTo('help') });
  button(menu, { ...box, id: 'settings', x: next, label: 'Settings', onPress: goTo('settings') });
  button(menu, {
    ...box,
    id: 'arcade',
    x: area.right - width,
    label: 'Arcade',
    cue: 'back',
    onPress: () => app.leave(),
  });
}

const onlineStub = (pilots) => {
  if (pilots === null) {
    return 'Asking the server';
  }

  return pilots === 1 ? '1 pilot flying now' : `${pilots} pilots flying now`;
};

export const mode = {
  focus: 'dogfight',
  backdrop: 'attract',
  enter: (app) => app.choices.askWhoIsFlying(),

  draw(menu, app) {
    const { area } = menu;
    const note = area.isUpright ? '' : app.settings.name;
    const top = heading(menu, 'Choose your flight', { note });
    const row = area.isPhone ? 30 : 20;
    const room = area.bottom - top - row - (area.isPhone ? 10 : 26);
    const boxes = ticketBoxes(area, { top, room });

    TICKETS.forEach((ticket, i) =>
      drawTicket(menu, ticket, {
        box: boxes[i],
        artShare: area.isUpright ? 0.38 : 0.45,
        stub:
          ticket.stub ??
          (app.choices.isServerSilent ? 'No answer. Try it' : onlineStub(app.choices.pilots)),
        onPress: () => app.choices.setMode(ticket.id),
      }),
    );

    const { y, height } = boxes[boxes.length - 1];
    drawSmallButtons(menu, app, { y: y + height + 8, height: row });

    menu.listen({ back: () => app.go('title') });
    hints(menu, { accept: 'Choose', back: 'Back' });
  },
};
