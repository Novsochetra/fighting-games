import { describe, expect, it } from 'vitest';
import { basicDemosOf } from '../../../src/data/move-demos/basics.js';
import { controlInput, controlTip } from '../../../src/ui/help/control-inputs.js';
import { controlsHtml } from '../../../src/ui/help/help-controls.js';

const demos = basicDemosOf('bokator');
const runWith = (steering) => {
  const player = { device: 'touch', steering };

  return [controlInput('run', player), controlTip(demos[0], player)];
};

describe('the Controls page', () => {
  it.each(['touch', 'keys', 'pad'])('says what every button is on %s', (device) => {
    const steering = { stick: 'fixed', dpad: false };

    for (const { id } of demos) {
      expect(controlInput(id, { device, steering }), id).toBeTruthy();
    }
  });

  it('steers the way the player set the touch controls', () => {
    expect(runWith({ stick: 'fixed', dpad: false })).toEqual([
      'Stick',
      'Drag the stick in the bottom-left corner.',
    ]);
    expect(runWith({ stick: 'hidden', dpad: false })[1]).toContain('Drag anywhere');
    expect(runWith({ stick: 'fixed', dpad: true })[1]).toContain('d-pad');
  });

  it('lists the keys that play no move under the others', () => {
    const steering = { stick: 'fixed', dpad: false };
    const html = controlsHtml({ demos, demo: demos[0], device: 'keys', steering });

    expect(html).toContain('Full screen');
    expect(html).toContain('<kbd class="k">Esc / P</kbd>');
  });
});
