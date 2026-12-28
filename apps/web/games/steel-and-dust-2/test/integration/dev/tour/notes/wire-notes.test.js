// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

import { wireNotes } from '../../../../../dev/tour/src/notes/wire-notes.js';
import { missionAt } from '../../../../../src/data/missions/index.js';

const PAGE = path.join(import.meta.dirname, '../../../../../dev/tour/index.html');
const KOH_KER = 16;
const VIEW = { left: 0, top: 0, width: 768, height: 432 };

const settled = () => new Promise((resolve) => setTimeout(resolve));
const part = (name) => document.querySelector(`[data-note="${name}"]`);

let game;
let time;
let notes;
let sent;
let marked;
let markAnswer;
let answer;

// happy-dom paints nothing and lays nothing out: the view is twice the game's size, at the corner
function fakeScreen() {
  const context = { drawImage: vi.fn(), strokeRect: vi.fn() };
  vi.spyOn(HTMLCanvasElement.prototype, 'getContext').mockReturnValue(context);
  vi.spyOn(HTMLCanvasElement.prototype, 'toDataURL').mockReturnValue('data:image/png;base64,AA==');
  vi.spyOn(Element.prototype, 'getBoundingClientRect').mockReturnValue(VIEW);
  part('layer').setPointerCapture = () => {};
}

function point(type, x, y) {
  const event = new MouseEvent(type, { clientX: x, clientY: y, button: 0, bubbles: true });
  part('layer').dispatchEvent(event);
}

function press(key, target = document.body) {
  return notes.onKey({ key, target });
}

function mark() {
  press('n');
  point('pointerdown', 100, 80);
  point('pointermove', 200, 160);
  point('pointerup', 200, 160);
}

async function saveWith(words) {
  part('words').value = words;
  part('form').dispatchEvent(new Event('submit', { cancelable: true }));
  await settled();
}

beforeEach(() => {
  const [, body] = readFileSync(PAGE, 'utf8').split(/<body>|<\/body>/);
  document.body.innerHTML = body.replace(/<iframe.*?<\/iframe>/s, '');
  fakeScreen();
  const canvas = document.createElement('canvas');
  const frame = {
    contentDocument: { getElementById: () => canvas },
    getBoundingClientRect: () => VIEW,
  };

  game = { mode: 'play', missionIndex: KOH_KER, camera: { x: 300 }, stage: { zoneIndex: 0 } };
  time = { paused: false };
  sent = [];
  marked = [];
  markAnswer = { ok: true };
  answer = { ok: true, status: 200, json: async () => ({ key: 'SAD-8', picture: true }) };
  window.fetch = async (_, { body: text }) => {
    sent.push(JSON.parse(text));

    return answer;
  };
  notes = wireNotes({
    doc: document,
    game,
    frame,
    tour: { time, refreshPause: () => {} },
    piecesIn: (area) => [`piece at ${area.left}`],

    mark: async ({ area, cameraX }, words) => {
      marked.push({ area, cameraX, words });

      return markAnswer;
    },
  });
});

afterEach(() => vi.restoreAllMocks());

describe('a note on the map tour', () => {
  it('holds the road still, marks a box, saves it with its words and plays on', async () => {
    mark();
    expect(time.paused).toBe(true);
    expect(part('form').hidden).toBe(false);

    await saveWith('tree floats');

    expect(sent).toHaveLength(1);
    expect(sent[0].title).toMatch(/^Tour note: tree floats/);
    expect(sent[0].description).toContain('x 350 to 400, y 40 to 80');
    expect(sent[0].description).toContain('- piece at 350');
    expect(sent[0].picture).toBe('data:image/png;base64,AA==');
    expect(part('status').textContent).toBe('Saved as SAD-8.');
    expect(notes.isOpen()).toBe(false);
    expect(time.paused).toBe(false);
  });

  it('is a mark for the scene checker too, once its ticket is saved', async () => {
    mark();
    await saveWith('tree floats');

    const area = { left: 50, top: 40, width: 50, height: 40 };
    expect(marked).toEqual([{ area, cameraX: 300, words: 'tree floats' }]);
  });

  it('keeps its ticket when it cannot be a mark, and says why', async () => {
    markAnswer = { ok: false, message: 'There is no scan yet.' };
    mark();
    await saveWith('tree floats');

    expect(part('status').textContent).toBe(
      'Saved as SAD-8. It is not a mark: There is no scan yet.',
    );
    expect(notes.isOpen()).toBe(false);
  });

  it('is no mark while its ticket is not saved', async () => {
    answer = { ok: false, status: 502, json: async () => ({ error: 'Log in first.' }) };
    mark();
    await saveWith('tree floats');

    expect(marked).toEqual([]);
  });

  it('says which ride it is about when it is written on one', async () => {
    const [zone] = missionAt(KOH_KER).zones.flatMap(({ exit }, i) => (exit ? [i] : []));
    Object.assign(game.stage, { zoneIndex: zone, exit: { phase: 'ride', time: 210, length: 420 } });
    mark();
    await saveWith('rope is too thin');

    expect(sent[0].description).toContain('50% of the way, tick 210 of 420');
    expect(sent[0].description).not.toContain('piece at');
  });

  it('keeps the words when the save fails, to be saved again', async () => {
    answer = { ok: false, status: 502, json: async () => ({ error: 'Log in first.' }) };
    mark();
    await saveWith('tree floats');

    expect(part('problem').textContent).toBe('Log in first.');
    expect(part('words').value).toBe('tree floats');
    expect(notes.isOpen()).toBe(true);
  });

  it('cannot be let go of while it saves, so a save that fails has its box to go back to', async () => {
    let refuse;
    window.fetch = () => new Promise((_, reject) => (refuse = reject));
    mark();
    await saveWith('tree floats');

    expect(part('cancel').disabled).toBe(true);
    press('Escape');
    part('cancel').click();
    part('open').click();
    expect(notes.isOpen()).toBe(true);

    refuse(new TypeError('Failed to fetch'));
    await settled();
    expect(part('problem').textContent).toMatch(/npm run dev/);
    expect(part('box').hidden).toBe(false);
    expect(part('cancel').disabled).toBe(false);
  });

  it('drops a box whose drag is cancelled, but keeps one already drawn', () => {
    mark();
    point('pointercancel', 200, 160);
    expect(part('box').hidden).toBe(false);

    point('pointerdown', 100, 80);
    point('pointercancel', 100, 80);
    expect(part('box').hidden).toBe(true);
  });

  it('asks for words before it saves', async () => {
    mark();
    await saveWith('  ');

    expect(sent).toEqual([]);
    expect(part('problem').textContent).toMatch(/few words/);
  });

  it('closes on Escape, leaving a tour that was paused paused', () => {
    time.paused = true;
    mark();

    expect(press('Escape')).toBe(true);
    expect(notes.isOpen()).toBe(false);
    expect(time.paused).toBe(true);
  });

  it('leaves an N typed in a field to the field, and needs a mission in play', () => {
    expect(press('n', document.querySelector('select'))).toBe(false);

    game.mode = 'title';
    press('n');
    expect(notes.isOpen()).toBe(false);
    expect(part('status').textContent).toBe('Start a mission first.');
  });
});
