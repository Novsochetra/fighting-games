import { keyRuns, runsHtml } from './key-runs.js';

const damageHtml = (damage) =>
  damage ? `<span class="demo-damage">Damage <b>${damage}</b></span>` : '';

function rowHtml({ id, name, input, aside }, pickedId) {
  return `<button type="button" class="demo-row" data-demo="${id}" aria-pressed="${id === pickedId}">
    <span class="demo-row-name">${name}${input ? `<small>${input}</small>` : ''}</span>${aside ?? ''}
  </button>`;
}

function groupHtml({ title, rows }, pickedId) {
  const heading = title ? `<div class="demo-group">${title}</div>` : '';

  return heading + rows.map((row) => rowHtml(row, pickedId)).join('');
}

// demo-stage.js lays its canvas into `.demo-screen`
export function demoPage({ demo, damage, about, groups, foot = '', device }) {
  return `<div class="demo">
    <div class="demo-show">
      <div class="demo-screen" role="img" aria-label="${demo.name}, played by itself"></div>
      ${runsHtml(keyRuns(demo.steps, device))}
      <div class="demo-about">
        <p class="demo-title"><b>${demo.name}</b>${damageHtml(damage)}</p>
        <p class="demo-tip">${about}</p>
      </div>
    </div>
    <div class="scroll demo-list">${groups.map((group) => groupHtml(group, demo.id)).join('')}${foot}</div>
  </div>`;
}
