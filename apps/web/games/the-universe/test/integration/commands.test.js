import { beforeEach, describe, expect, it } from 'vitest';
import { KEY_GUIDE } from '../../src/data/keys.js';
import { createCommands } from '../../src/hud/commands.js';
import { shortcutFor } from '../../src/input/shortcuts.js';

let said;
let ui;
let buttons;
let commands;

const saying =
  (name) =>
  (...words) =>
    said.push([name, ...words].join(' '));

beforeEach(() => {
  said = [];
  buttons = { act: { hidden: false, click: saying('act') } };
  ui = {
    g: { mode: 'orbit', opt: { lamp: true }, takeOff: saying('takeOff') },
    playing: false,
    messages: { flash: saying('flash') },
    ...Object.fromEntries(
      ['board', 'land', 'openMap', 'comeToShip', 'toggleShip', 'setPlay'].map((name) => [
        name,
        saying(name),
      ]),
    ),
  };
  commands = createCommands(ui, (id) => buttons[id]);
});

describe('the commands of the keys', () => {
  it('has one for every key of the guide', () => {
    const asked = KEY_GUIDE.flatMap(({ id, keys }) =>
      keys
        .flatMap(({ codes }) => codes)
        .map((code) => shortcutFor(code, { situation: id, isPanelOpen: false })?.command),
    ).filter(Boolean);

    expect(asked.filter((name) => !commands[name])).toEqual([]);
  });

  it('goes far off among the stars, and back to the ship with the same key', () => {
    commands.map();
    ui.g.mode = 'map';
    commands.map();

    expect(said).toEqual(['openMap', 'comeToShip']);
  });

  it('does not open the map in the middle of a flight', () => {
    ui.g.mode = 'warp';
    commands.map();

    expect(said).toEqual([]);
  });

  it('boards the ship from the planets, and hides or shows it anywhere in flight', () => {
    commands.ship();
    ['ship', 'deep', 'map'].forEach((mode) => {
      ui.g.mode = mode;
      commands.ship();
    });

    expect(said).toEqual(['board', 'toggleShip', 'toggleShip', 'toggleShip']);
  });

  it('presses no button that is hidden', () => {
    buttons.act.hidden = true;
    commands.mainButton();
    commands.land();

    expect(said).toEqual([]);
  });

  it('turns the light off and on, and says so', () => {
    commands.lamp();
    commands.lamp();

    expect(said).toEqual(['flash Light off', 'flash Light on']);
  });
});
