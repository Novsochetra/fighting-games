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

function showZones(controls, missionIndex, onPick) {
  const doc = controls.zones.ownerDocument;
  const zones = MISSIONS[missionIndex].zones.map((zone, i) => {
    const item = button(doc, String(i + 1), () => onPick(i));
    item.dataset.name = `${i + 1} ${zone.label}`;

    return item;
  });
  controls.zones.replaceChildren(...zones);
  countMarks(controls, new Map());
}

export function countMarks(controls, counts) {
  [...controls.zones.children].forEach((item, i) => {
    const count = counts.get(String(i)) ?? 0;
    const name = count ? `${item.dataset.name}: ${count} to look at` : item.dataset.name;
    item.title = `Go to ${name}`;
    item.setAttribute('aria-label', name);
    item.dataset.count = count || '';
  });
}

export function followMission(controls, onPick) {
  const showPicked = () => showZones(controls, Number(controls.mission.value), onPick);
  showPicked();
  controls.mission.addEventListener('change', showPicked);
}

// a select says nothing when code sets it, and the zones and the marks go by its `change`
export function pickMission(controls, missionIndex) {
  if (controls.mission.value !== String(missionIndex)) {
    controls.mission.value = String(missionIndex);
    controls.mission.dispatchEvent(new Event('change'));
  }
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
