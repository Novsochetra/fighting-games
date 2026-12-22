import { AIRCRAFT } from '../data/aircraft.js';
import { drawCard } from '../ui/cards.js';
import { write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { drawSilhouette } from '../ui/silhouette.js';
import { heading } from '../ui/heading.js';
import { button, chooser, hints } from '../ui/widgets.js';
import { takeOffButton } from './hangar.js';
import { roomRules } from './room-rules.js';

const SEATS = 8;

function drawSeat(pixels, { x, y, width, height }, { pilot, isYou, isMaker, isBot }) {
  const line = isYou ? PAINT.orange : PAINT.slate;
  drawCard(pixels, { x, y, width, height, line: pilot || isBot ? line : PAINT.dusk, grid: false });
  const middle = y + Math.floor(height / 2) - 3;
  if (!pilot) {
    write(pixels, isBot ? 'Bot' : 'Free', { x: x + 28, y: middle, color: PAINT.slate });
    return;
  }

  const size = height - 6;
  const { id } = AIRCRAFT[pilot.look] ?? AIRCRAFT[0];
  drawSilhouette(pixels, id, { x: x + 5, y: y + 3, size, color: line });
  const color = isYou ? PAINT.orange : PAINT.bone;
  write(pixels, pilot.name, { x: x + 28, y: middle, color });
  const isReady = pilot.ready || isMaker;
  pixels.box([x + width - 14, middle + 1, 6, 5], isReady ? PAINT.teal : PAINT.wine);
}

function drawSeats(menu, room, { x, y, width, height }) {
  const { pilots, settings, maker } = room.now;
  const across = Math.floor((width - 6) / 2);
  const bots = Math.min(settings.bots, SEATS - pilots.length);

  for (let i = 0; i < SEATS; i++) {
    const pilot = pilots[i];
    const box = {
      x: x + (i % 2) * (across + 6),
      y: y + Math.floor(i / 2) * (height + 4),
      width: across,
      height,
    };
    drawSeat(menu.pixels, box, {
      pilot,
      isYou: pilot?.id === room.you,
      isMaker: pilot?.id === maker,
      isBot: !pilot && i < pilots.length + bots,
    });
  }
}

function drawRules(menu, room, box) {
  roomRules(room.now.settings).forEach(({ id, label, value, change }, i) =>
    chooser(menu, {
      id: `rule-${id}`,
      label,
      value,
      wide: 88,
      locked: !room.isMaker(),
      ...box,
      y: box.y + i * (box.height + 4),
      onStep: (by) => room.isMaker() && room.say({ type: 'set', ...change(by) }),
    }),
  );
}

function drawGo(menu, app, box) {
  const { room } = app;
  if (room.isMaker()) {
    const waiting = room.now.pilots.some(({ id, ready }) => id !== room.you && !ready);
    const label = waiting ? 'Start anyway' : 'Start';
    const go = takeOffButton(app, label, () => room.say({ type: 'start' }));
    button(menu, { ...box, ...go, align: 'center', tone: PAINT.teal });

    return;
  }

  const you = room.now.pilots.find(({ id }) => id === room.you);
  const isReady = Boolean(you?.ready);
  const label = isReady ? 'Ready. Waiting' : 'I am ready';
  const onPress = () => room.say({ type: 'ready', ready: !isReady });
  button(menu, {
    ...box,
    id: 'go',
    label,
    align: 'center',
    tone: PAINT.teal,
    cue: 'ready',
    onPress,
  });
}

function placesFor({ left, right, width, isPhone, isUpright }, top) {
  const row = isPhone ? 25 : 20;
  const seat = isPhone ? 24 : 26;
  if (isUpright) {
    const y = top + 18;

    return {
      row,
      seats: { x: left, y, width, height: seat },
      side: { x: left, y: y + (seat + 4) * 4 + 6, width, height: row },
    };
  }

  const wide = isPhone ? 180 : 200;

  return {
    row,
    seats: { x: left, y: top + 8, width: Math.min(300, width - wide - 20), height: seat },
    side: { x: right - wide, y: top + 8, width: wide, height: row },
  };
}

function drawHead(menu, room) {
  const { pixels, area } = menu;
  const note = 'Friends join with this code';
  const top = heading(menu, 'Your room', area.isUpright ? {} : { note });
  const code = { x: area.right, size: 2, gap: 2, align: 'right', color: PAINT.gold };
  write(pixels, room.code, { ...code, y: area.top + (area.isUpright ? 0 : 13), edge: PAINT.ink });

  if (area.isUpright) {
    const place = { x: area.right, y: top, align: 'right' };
    write(pixels, note, { ...place, color: PAINT.bone, edge: PAINT.ink });
  }

  return top;
}

export const lobby = {
  focus: 'go',
  backdrop: 'hangar',

  draw(menu, app) {
    const { room } = app;
    if (!room?.now) {
      return;
    }

    const { area } = menu;
    const { row, seats, side } = placesFor(area, drawHead(menu, room));
    drawSeats(menu, room, seats);
    drawRules(menu, room, side);
    drawGo(menu, app, { ...side, y: side.y + (row + 4) * 4 + 4, height: row + 6 });

    const base = area.bottom - row - (area.isPhone ? 0 : 16);
    const small = { y: base, height: row, width: 92 };
    const leave = () => app.keeper.quit();
    button(menu, {
      ...small,
      id: 'leave',
      x: area.left,
      label: 'Leave',
      cue: 'back',
      onPress: leave,
    });
    const next = { ...small, id: 'jet', x: area.left + 98, width: 110 };
    button(menu, { ...next, label: 'Next jet', onPress: () => app.choices.stepJet(1) });

    menu.listen({ back: leave, cycle: (by) => app.choices.stepJet(by) });
    hints(menu, { cycle: 'Next jet', accept: 'Choose', back: 'Leave' });
  },
};
