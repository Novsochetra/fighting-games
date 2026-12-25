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
      ['go', 'board', 'land', 'openMap', 'shutMap', 'setPlay'].map((name) => [name, saying(name)]),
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

  it('opens the map, and closes it with the same key', () => {
    commands.map();
    ui.g.mode = 'map';
    commands.map();

    expect(said).toEqual(['openMap', 'shutMap']);
  });

  it('does not open the map in the middle of a flight', () => {
    ui.g.mode = 'warp';
    commands.map();

    expect(said).toEqual([]);
  });

  it('boards the ship, and leaves it with the same key', () => {
    commands.ship();
    ui.g.mode = 'ship';
    commands.ship();

    expect(said).toEqual(['board', 'go -1']);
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
