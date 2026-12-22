import { HEROES } from '../../../src/data/heroes.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { SPEEDS } from './time-control.js';

const FIRST_NEW_MISSION = 12;

export function findControls(root) {
  const pick = (name) => root.querySelector(`[data-do="${name}"]`);
  const names = ['mission', 'hero', 'start', 'pause', 'step', 'speed', 'skip'];
  const controls = Object.fromEntries(names.map((name) => [name, pick(name)]));
  const toggles = ['autopilot', 'quick', 'stop'].map((name) => [name, pick(name)]);

  return {
    ...controls,
    ...Object.fromEntries(toggles),
    zones: root.querySelector('[data-zones]'),
    status: root.querySelector('[data-status]'),
    stuck: root.querySelector('[data-stuck]'),
  };
}

function option(select, value, label) {
  const item = select.ownerDocument.createElement('option');
  Object.assign(item, { value: String(value), textContent: label });
  select.append(item);
}

export function fillChoices(controls, heroId) {
  MISSIONS.forEach((mission, i) =>
    option(controls.mission, i, `${mission.number} ${mission.name}`),
  );
  controls.mission.value = String(FIRST_NEW_MISSION);

  HEROES.forEach((hero) => option(controls.hero, hero.id, hero.name));
  controls.hero.value = heroId;

  SPEEDS.forEach((speed) => option(controls.speed, speed, `${speed}×`));
}

function button(doc, label, onClick) {
  const item = doc.createElement('button');
  Object.assign(item, { type: 'button', textContent: label });
  item.addEventListener('click', onClick);

  return item;
}

export function showZones(controls, missionIndex, onPick) {
  const doc = controls.zones.ownerDocument;
  const zones = MISSIONS[missionIndex].zones.map((zone, i) =>
    button(doc, `${i + 1} ${zone.label}`, () => onPick(i)),
  );
  controls.zones.replaceChildren(...zones);
}

export function markZone(controls, zoneIndex) {
  [...controls.zones.children].forEach((item, i) => {
    item.setAttribute('aria-current', String(i === zoneIndex));
  });
}

export function showStuck(controls, stuck, onGo) {
  const doc = controls.stuck.ownerDocument;
  const rows = stuck.map((spot) => {
    const row = doc.createElement('li');
    row.append(
      `${spot.zone}, x ${spot.x} `,
      button(doc, 'Go there', () => onGo(spot)),
    );

    return row;
  });
  controls.stuck.replaceChildren(...rows);
}
