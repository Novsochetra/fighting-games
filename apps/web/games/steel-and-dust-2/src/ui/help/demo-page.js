import { DEMO_PRESSES } from '../../data/move-demos/presses.js';
import { inputLabel } from './key-label.js';

const isPicked = (picked) => `aria-selected="${picked}"`;

export function heroTabs(heroes, heroId) {
  const tabs = heroes
    .map(
      ({ id, name }) =>
        `<button type="button" data-demo-hero="${id}" ${isPicked(id === heroId)}>${name}</button>`,
    )
    .join('');

  return `<div class="tabs hero-tabs">${tabs}</div>`;
}

function demoTab({ id, name, note }, picked) {
  const aside = note ? `<span class="demo-note">${note}</span>` : '';

  return `<button type="button" data-demo="${id}" ${isPicked(id === picked.id)}>${name}${aside}</button>`;
}

function demoTabs({ kinds, demos, picked }) {
  return kinds
    .map(([kind, title]) => {
      const tabs = demos
        .filter((demo) => demo.kind === kind)
        .map((demo) => demoTab(demo, picked))
        .join('');

      return `<div class="group">${title}</div><div class="tabs">${tabs}</div>`;
    })
    .join('');
}

export function keysOf(step, touch) {
  const { keys, touch: buttons } = DEMO_PRESSES[step];

  return inputLabel(touch && buttons ? buttons : keys, touch);
}

const demoKeys = ({ steps }, touch) =>
  steps.map((step) => `<li class="demo-key">${keysOf(step, touch)}</li>`).join('');

// a list of moves beside the one picked, played in the game itself by the stage laid into
// `.demo-screen` (demo-stage.js), which lights each key as it is pressed; `about` is what stands
// under it
export function demoPage({ kinds, demos, picked, about, touch }) {
  return `<div class="demo">
    <div class="demo-show">
      <div class="demo-screen" role="img" aria-label="${picked.name}, played by itself"></div>
      <ol class="demo-keys">${demoKeys(picked, touch)}</ol>
      <p class="demo-tip"><b>${picked.name}.</b> ${about}</p>
    </div>
    <div class="demo-list">${demoTabs({ kinds, demos, picked })}</div>
  </div>`;
}
