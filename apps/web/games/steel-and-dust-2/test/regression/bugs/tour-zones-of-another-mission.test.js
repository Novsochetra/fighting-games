// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { beforeEach, describe, expect, it, vi } from 'vitest';

import { restore } from '../../../dev/tour/src/editor/editor-persist.js';
import { keepEditor } from '../../../dev/tour/src/editor/editor-store.js';
import { createEditSession } from '../../../dev/tour/src/editor/edit-session.js';
import {
  fillChoices,
  findControls,
  followMission,
  pickMission,
} from '../../../dev/tour/src/panel.js';
import { MISSIONS } from '../../../src/data/missions/index.js';

vi.mock('../../../dev/tour/src/editor/edit-mode.js', () => ({ startEditing: vi.fn() }));

const PAGE = path.join(import.meta.dirname, '../../../dev/tour/index.html');
const LAST = MISSIONS.length - 1;

let controls;
const shownZones = () => [...controls.zones.children].map(({ dataset }) => dataset.name);
const zonesOf = (index) => MISSIONS[index].zones.map(({ label }, i) => `${i + 1} ${label}`);

beforeEach(() => {
  const [, body] = readFileSync(PAGE, 'utf8').split(/<body>|<\/body>/);
  document.body.innerHTML = body.replace(/<iframe.*?<\/iframe>/s, '');
  sessionStorage.clear();
  controls = findControls(document);
  fillChoices(controls, 'moss');
  followMission(controls, () => {});
});

describe('the zone buttons of the map tour', () => {
  it('are those of the mission a saved edit brings back after the page loads again', () => {
    const session = createEditSession(new Map());
    keepEditor(sessionStorage, { session, view: { mission: LAST, cameraX: 0, editing: true } });
    const start = vi.fn();
    const panel = { status: document.querySelector('[data-edit-status]') };
    restore({ session, live: {}, controls, win: window, start, panel });

    expect(start).toHaveBeenCalled();
    expect(shownZones()).toEqual(zonesOf(LAST));
  });

  it('are those of the mission a stuck spot is in', () => {
    pickMission(controls, 3);

    expect(shownZones()).toEqual(zonesOf(3));
  });

  it('are left alone when the mission is picked already', () => {
    const heard = vi.fn();
    pickMission(controls, 3);
    controls.mission.addEventListener('change', heard);
    pickMission(controls, 3);

    expect(heard).not.toHaveBeenCalled();
  });
});
