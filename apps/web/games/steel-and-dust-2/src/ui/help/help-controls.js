import { controlInput, controlTip, MORE_INPUTS } from './control-inputs.js';
import { demoPage } from './demo-page.js';
import { keycap } from './key-label.js';

const moreRow = ([name, input]) =>
  `<div class="demo-row"><span class="demo-row-name">${name}</span>${keycap(input)}</div>`;

export function controlsHtml({ demos, demo, device, steering }) {
  const rows = demos.map(({ id, name }) => ({
    id,
    name,
    aside: keycap(controlInput(id, { device, steering })),
  }));

  return demoPage({
    demo,
    about: controlTip(demo, { device, steering }),
    groups: [{ rows }],
    foot: MORE_INPUTS[device].map(moreRow).join(''),
    device,
  });
}
