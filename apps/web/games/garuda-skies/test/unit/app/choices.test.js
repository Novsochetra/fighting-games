import { describe, expect, it, vi } from 'vitest';
import { Choices } from '../../../src/app/choices.js';
import { AIRCRAFT } from '../../../src/data/aircraft.js';

const LAST = AIRCRAFT.length - 1;

function choicesOf(settings = {}, fetch = vi.fn()) {
  const app = {
    settings: { look: 0, map: 0, ...settings },
    window: { fetch, location: { protocol: 'http:', hostname: 'localhost' } },
    room: { say: vi.fn() },
    keeper: { join: vi.fn() },
    worlds: { want: vi.fn() },
    scenery: { renew: vi.fn() },
    audio: { play: vi.fn() },
    menu: { focus: null },
    go: vi.fn(),
    mapId: () => 'angkor',
    save: (patch) => Object.assign(app.settings, patch),
  };

  return { app, choices: new Choices(app) };
}

describe('the room code', () => {
  it('joins the room with its sixth letter, and never before', () => {
    const { app, choices } = choicesOf();
    [...'ABC23'].forEach((letter) => choices.typeLetter(letter));
    expect(app.keeper.join).not.toHaveBeenCalled();

    choices.typeLetter('Z');

    expect(app.keeper.join).toHaveBeenCalledExactlyOnceWith({ role: 'join', code: 'ABC23Z' });
  });

  it('holds six letters at most', () => {
    const { choices } = choicesOf();
    [...'ABC23ZQ'].forEach((letter) => choices.typeLetter(letter));

    expect(choices.typed).toBe('ABC23Z');
  });

  it('loses its last letter to Erase, and an empty one stays empty', () => {
    const { choices } = choicesOf();
    choices.typeLetter('A');
    choices.typeLetter('B');
    choices.eraseLetter();
    expect(choices.typed).toBe('A');

    choices.eraseLetter();
    choices.eraseLetter();

    expect(choices.typed).toBe('');
  });
});

describe('the jet', () => {
  it('goes round from the last to the first, and back', () => {
    const { app, choices } = choicesOf({ look: LAST });
    choices.stepJet(1);
    expect(app.settings.look).toBe(0);

    choices.stepJet(-1);

    expect(app.settings.look).toBe(LAST);
  });

  it('is told to the room and keeps the one before it to compare with', () => {
    const { app, choices } = choicesOf({ look: 1 });
    choices.pickJet(3);

    expect(app.room.say).toHaveBeenCalledWith({ type: 'look', look: 3 });
    expect(choices.lastLook).toBe(1);
  });

  it('is picked by its number, and a number without a jet does nothing', () => {
    const { app, choices } = choicesOf();

    expect(choices.pickByKey('Digit3')).toBe(true);
    expect(app.settings.look).toBe(2);
    expect(choices.pickByKey('Digit9')).toBe(false);
    expect(choices.pickByKey('KeyA')).toBe(false);
    expect(app.settings.look).toBe(2);
  });
});

describe('the way through the menu', () => {
  it('asks for the world while the jet is picked, so it is ready sooner', () => {
    const { app, choices } = choicesOf();
    choices.setMap(1);

    expect(app.settings.map).toBe(1);
    expect(app.worlds.want).toHaveBeenCalledWith('angkor');
    expect(app.go).toHaveBeenCalledWith('hangar');
  });

  it('leads online play to its own screen and the rest to the maps', () => {
    const { app, choices } = choicesOf();
    choices.setMode('online');
    choices.setMode('practice');

    expect(app.go.mock.calls).toEqual([['online'], ['map']]);
  });
});

describe('the count of pilots online', () => {
  it('is what the live service says', async () => {
    const answer = { ok: true, json: async () => ({ pilots: 4 }) };
    const { choices } = choicesOf({}, async () => answer);
    await choices.askWhoIsFlying();

    expect(choices).toMatchObject({ pilots: 4, isServerSilent: false });
  });

  it('is unknown when the live service does not answer', async () => {
    const { choices } = choicesOf({}, async () => {
      throw new TypeError('no network');
    });
    await choices.askWhoIsFlying();

    expect(choices).toMatchObject({ pilots: null, isServerSilent: true });
  });
});
