import { BOT_LEVELS } from '../data/rules.js';
import { WORLDS } from '../data/worlds.js';
import { drawCard, outline } from '../ui/cards.js';
import { write, writeLines } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { drawPicture } from '../ui/pictures.js';
import { heading } from '../ui/heading.js';
import { button, chooser, hints } from '../ui/widgets.js';

const wrapTo = (value, count) => (value + count) % count;

function placesFor({ left, right, bottom, width, isPhone, isUpright }, { top, wanted }) {
  const base = bottom - (isPhone ? 0 : 16);
  const beside = isPhone ? 172 : 200;
  const wide = isUpright ? width : beside;
  const height = Math.min(wanted, base - top - 2);

  const room = isUpright ? width - 16 : width - wide - 34;
  const each = Math.min(118, Math.floor(room / WORLDS.length));
  const strip = { left, width: each, height: Math.round(each * 0.56) };
  const foot = isUpright ? base - height - 12 : base;

  return {
    card: { x: right - wide, y: base - height, width: wide, height },
    strip: { ...strip, y: foot - strip.height },
  };
}

function drawStrip(menu, app, { left, y, width, height }) {
  const { pixels } = menu;
  WORLDS.forEach(({ id, name }, i) => {
    const x = left + i * (width + 8);
    const isChosen = app.settings.map === i;
    const spot = { id: `map${i}`, x, y: isChosen ? y - 5 : y, width, height };
    const { isFocused } = menu.spot({
      ...spot,
      onFocus: () => app.save({ map: i }),
      onPress: () => app.choices.setMap(i),
    });
    const picture = app.pictures.get(id);
    pixels.box([x + 2, spot.y + 2, width, height], PAINT.ink);
    pixels.box([x, spot.y, width, height], PAINT.night);
    if (picture) {
      drawPicture(pixels, picture, [x, spot.y, width, height]);
    }

    pixels.box([x, spot.y + height - 13, width, 13], isChosen ? PAINT.orange : PAINT.night);
    const label = { x: x + 5, y: spot.y + height - 10, color: isChosen ? PAINT.ink : PAINT.bone };
    write(pixels, name.split(' ')[0], label);
    pixels.frame([x, spot.y, width, height], isFocused || isChosen ? PAINT.orange : PAINT.slate);
  });
}

function drawMatchRules(menu, app, box) {
  const { settings } = app;
  const { height } = box;
  chooser(menu, {
    ...box,
    id: 'rivals',
    label: 'Rivals',
    wide: 60,
    value: settings.bots,
    onStep: (by) => app.save({ bots: 1 + wrapTo(settings.bots - 1 + by, 5) }),
  });
  chooser(menu, {
    ...box,
    y: box.y + height + 4,
    id: 'level',
    label: 'Skill',
    wide: 78,
    value: BOT_LEVELS[settings.level].name,
    onStep: (by) => app.save({ level: wrapTo(settings.level + by, BOT_LEVELS.length) }),
  });
}

function drawInfo(menu, app, box) {
  const { pixels, area } = menu;
  const world = WORLDS[app.settings.map];
  drawCard(pixels, box);
  outline(pixels, box, PAINT.slate);
  const inner = { x: box.x + 10, width: box.width - 20 };
  const place = { ...inner, y: box.y + 11 };
  const used = writeLines(pixels, world.name, { ...place, size: 2, color: PAINT.gold, gap: 5 });
  writeLines(pixels, world.note, { ...inner, y: place.y + used + 3, color: PAINT.bone });

  const height = area.isPhone ? 27 : 20;
  const go = { ...inner, y: box.y + box.height - height - 9, height };
  if (app.choices.mode === 'dogfight') {
    drawMatchRules(menu, app, { ...inner, y: go.y - (height + 4) * 2 - 2, height });
  }

  button(menu, { ...go, id: 'go', label: 'Choose a jet', onPress: () => app.choices.setMap() });
}

export const map = {
  focus: (app) => `map${app.settings.map}`,
  covers: true,

  draw(menu, app) {
    const { pixels, area } = menu;
    const picture = app.pictures.get(app.mapId());
    if (picture) {
      const pan = Math.sin(menu.time * 0.25) * 0.8;
      drawPicture(pixels, picture, [0, 0, pixels.width, pixels.height], pan);
    } else {
      pixels.box([0, 0, pixels.width, pixels.height], PAINT.navy);
    }

    const top = heading(menu, 'Choose a world', { onBack: () => app.go('mode') });
    const wanted = app.choices.mode === 'dogfight' ? 178 : 124;
    const { card, strip } = placesFor(area, { top, wanted });
    drawInfo(menu, app, card);
    drawStrip(menu, app, strip);

    const turn = (by) => {
      menu.cue('move');
      app.save({ map: wrapTo(app.settings.map + by, WORLDS.length) });
      menu.focus = `map${app.settings.map}`;
    };
    menu.listen({
      back: () => app.go('mode'),
      cycle: turn,
      swipe: (length) => turn(length < 0 ? 1 : -1),
    });
    hints(menu, { move: 'Look', accept: 'Choose', back: 'Back' });
  },
};
