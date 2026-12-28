// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

import { wireMarks } from '../../../../../dev/tour/src/marks/wire-marks.js';

const PAGE = path.join(import.meta.dirname, '../../../../../dev/tour/index.html');
const LIGHT = 'One long clean line of light.';
const markAt = (x, more = {}) => ({
  ...{ id: `mark-${x}`, zone: '0', x, y: 90, width: 20, height: 20 },
  ...{ words: LIGHT, foundBy: 'code', sure: 'high', state: 'open', ...more },
});

const NO_MARKS = { marks: [], stops: [], scanned: [], notChecked: [] };

const settled = () => new Promise((resolve) => setTimeout(resolve));
const part = (name) => document.querySelector(`[data-marks="${name}"]`);
const numbers = () => [...document.querySelectorAll('.marks-number')];
const button = (text) =>
  [...part('panel').querySelectorAll('button')].find(({ textContent }) => textContent === text);

let answers;
let sent;
let counts;
let time;
let marks;

async function answerFrom(address, { method = 'GET', body } = {}) {
  const name = `${method} ${address.split('?')[0]}`;
  sent.push([name, body && JSON.parse(body)]);
  const { status = 200, ...value } = answers[name] ?? {};

  return { ok: status < 400, status, json: async () => value };
}

function marksAre(...list) {
  const answer = { ...NO_MARKS, marks: list, scanned: ['0'] };
  Object.assign(answers, { 'GET /api/dev/marks': answer, 'PUT /api/dev/marks': answer });
}

async function open() {
  const mission = document.querySelector('[data-do="mission"]');
  mission.innerHTML = '<option value="0">1</option>';
  time = { paused: false, steps: 0 };
  marks = wireMarks({
    doc: document,
    handle: { view: () => null },
    game: { mode: 'title', missionIndex: 0, stage: {} },
    frame: null,
    tour: { time, controls: { mission }, refreshPause: () => {}, ensureStarted: () => true },
    onCounts: (value) => (counts = value),
  });
  await settled();
}

beforeEach(() => {
  const [, body] = readFileSync(PAGE, 'utf8').split(/<body>|<\/body>/);
  document.body.innerHTML = body.replace(/<iframe.*?<\/iframe>/s, '');
  sent = [];
  answers = { 'GET /api/dev/check': { state: 'idle' }, 'GET /api/dev/marks': NO_MARKS };
  window.fetch = answerFrom;
});

afterEach(() => vi.restoreAllMocks());

describe('the marks on the map tour', () => {
  it('show as one row for all that say the same, numbered along the road', async () => {
    marksAre(markAt(700), markAt(100), markAt(300, { words: 'Floats.', sure: 'low' }));
    await open();

    const rows = [...part('list').children].map(({ textContent }) => textContent);
    expect(rows).toEqual([`${LIGHT}13`, 'Floats. Not sure.2']);
    expect(counts.get('0')).toBe(3);
  });

  it('take no room on a mission never scanned', async () => {
    await open();

    expect(part('panel').hidden).toBe(true);
  });

  it('bring the next one up when one is fixed', async () => {
    marksAre(markAt(100), markAt(300));
    await open();
    numbers()[0].click();
    marksAre(markAt(100, { state: 'fixed' }), markAt(300));
    button('Fixed').click();
    await settled();

    const change = { game: 'steel-and-dust-2', id: 'mark-100', state: 'fixed' };
    expect(sent.at(-1)).toEqual(['PUT /api/dev/marks', expect.objectContaining(change)]);
    expect(part('doneTitle').textContent).toBe('Done (1)');
    expect(numbers()).toHaveLength(1);
    expect(numbers()[0].getAttribute('aria-current')).toBe('true');
  });

  it('keep the list and say why when a change is refused', async () => {
    marksAre(markAt(100));
    await open();
    numbers()[0].click();
    answers['PUT /api/dev/marks'] = { status: 502, error: 'This mark is gone.' };
    button('It is fine').click();
    await settled();

    expect(part('status').textContent).toBe('This mark is gone.');
    expect(numbers()).toHaveLength(1);
  });

  it('go one by one with the arrow keys, and hide with M', async () => {
    marksAre(markAt(100), markAt(300));
    await open();
    const press = (key) => marks.onKey({ key, target: document.body });
    press('ArrowDown');
    press('ArrowDown');

    expect(numbers()[1].getAttribute('aria-current')).toBe('true');
    expect(press('m')).toBe(true);
    expect(part('show').getAttribute('aria-pressed')).toBe('false');
    expect(press('ArrowRight')).toBe(false);
  });

  it('plays on to a mark picked while the tour is paused before its art is in', async () => {
    marksAre(markAt(100));
    await open();
    time.paused = true;
    numbers()[0].click();

    expect(time.paused).toBe(false);
  });
});

describe('the check of a zone from the map tour', () => {
  it('says what failed and can be asked for again', async () => {
    await open();
    answers['GET /api/dev/check'] = { state: 'failed', words: 'No Chrome here.' };
    answers['POST /api/dev/check'] = { status: 409, error: 'A check is running.' };
    part('check').click();
    await settled();

    expect(part('status').textContent).toBe('A check is running.');
    expect(part('check').disabled).toBe(false);
  });

  it('loads the marks anew once it is done', async () => {
    await open();
    answers['GET /api/dev/check'] = { state: 'working', words: 'Opening the game' };
    part('check').click();
    await settled();
    expect(part('status').textContent).toBe('Opening the game…');
    expect(part('check').disabled).toBe(true);

    answers['GET /api/dev/check'] = { state: 'done', words: '' };
    marksAre(markAt(100));
    await expect.poll(() => numbers().length, { timeout: 2000 }).toBe(1);
    expect(part('check').disabled).toBe(false);
  });
});
