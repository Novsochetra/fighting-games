import { describe, expect, it } from 'vitest';
import { WEAPONS } from '../../../src/data/weapons/index.js';
import { controlsHtml } from '../../../src/ui/help/controls.js';
import { inputLabel, touchWords } from '../../../src/ui/help/key-label.js';
import { movesHtml } from '../../../src/ui/help/moves.js';
import { soundTestHtml } from '../../../src/ui/help/sound-test.js';

describe('help text', () => {
  it('names keys for keyboard players and buttons for touch players', () => {
    expect(inputLabel('↑ + J', false)).toBe('<kbd class="k">↑</kbd> + <kbd class="k">J</kbd>');
    expect(inputLabel('J J K', true)).toContain('ATTACK');
    expect(touchWords('J J K', true)).toBe('ATTACK ATTACK HEAVY');
    expect(touchWords('J J K', false)).toBe('J J K');
  });

  it('lists the touch controls first on touch screens', () => {
    expect(controlsHtml({ touch: true, stick: 'fixed' }).indexOf('Touch')).toBeLessThan(
      controlsHtml({ touch: true, stick: 'fixed' }).indexOf('Keyboard'),
    );
    expect(controlsHtml({ touch: false, stick: 'float' })).toContain('drag anywhere');
  });

  it('steers with the d-pad for a skin that has one', () => {
    const touchTable = controlsHtml({ touch: true, stick: 'fixed', dpad: true }).split(
      'Keyboard',
    )[0];
    expect(touchTable).toContain('press left or right on the d-pad');
    expect(touchTable).toContain('push the d-pad up or down, then HEAVY');
    expect(touchTable).not.toContain('stick');
  });

  it('shows every move with its damage and notes', () => {
    const html = movesHtml({ heroId: 'moss', demoId: 'C2', touch: false });
    expect(html).toContain('Crescent Moon.</b>');
    expect(html).toContain('Damage <b>20</b>');
    expect(html).toContain('Raises thorns');
    expect(html).toContain('Thornwood Requiem');
  });

  it("does not say that a hero's own weapon breaks, as it never does", () => {
    expect(movesHtml({ heroId: 'moss', touch: false })).toContain('<b>Sword.</b>');
    expect(movesHtml({ heroId: 'moss', touch: false })).not.toContain('Breaks');
  });

  it("shows the chosen Shade's style, signatures and ultimate", () => {
    const blue = movesHtml({ heroId: 'blue', demoId: 'K1', touch: false });
    expect(blue).toContain('Blue Shade: Frost Iai.');
    expect(blue).toContain('Freezes');
    expect(blue).toContain('Absolute Zero');
    const firefly = movesHtml({ heroId: 'firefly', demoId: 'L4', touch: false });
    expect(firefly).toContain('Fireflies');
    expect(firefly).toContain('Swarm Nova');
    expect(firefly).not.toContain('Thornwood Requiem');
    const ember = movesHtml({ heroId: 'ember', demoId: 'K3', touch: false });
    expect(ember).toContain('Ember Shade: Wildfire.');
    expect(ember).toContain('Flame pillars');
    expect(ember).toContain('Burns');
    expect(ember).toContain('Phoenix Pyre');
    expect(ember).toContain('Own techniques: Cinder Sweep, Flame Wall');
  });

  it("lists the chosen Shade's four techniques with their inputs", () => {
    const blue = movesHtml({ heroId: 'blue', demoId: 'S3', touch: false });
    const keys = ['K', 'K', 'K', 'J'].map(
      (key) => `<li class="demo-key"><kbd class="k">${key}</kbd></li>`,
    );
    expect(blue).toContain('Own techniques: Hoarfrost Draw, Winter Edge');
    expect(blue).toContain(`<ol class="demo-keys">${keys.join('')}</ol>`);
    expect(blue).toContain('<b>Shatterpoint.</b>');
    expect(blue).toContain('Shatters ice');
    expect(blue).toContain('Shade technique');
    const moss = movesHtml({ heroId: 'moss', demoId: 'AS', touch: true });
    expect(moss).toContain(
      'Seedfall.</b> Air <kbd class="k">HEAVY</kbd> <kbd class="k">ATTACK</kbd>',
    );
    expect(moss).toContain('Shade technique');
  });

  it("shows a bare-handed hero's own moves and combos", () => {
    const html = movesHtml({ heroId: 'breakspin', touch: false });
    expect(html).toContain('Own techniques: Side Kick, ');
    expect(html).toContain('Axe Kick, Windmill, then Flying Kick with a fire shadow behind it');
    expect(html).toContain(WEAPONS.fists.description);
    expect(html).not.toContain(WEAPONS.fists.tryCombos[0]);
  });

  it('names the weapon a hero has of his own, not the one his moves grew from', () => {
    const html = movesHtml({ heroId: 'redstorm', touch: false });
    expect(html).toContain('<b>Hook.</b> A crimson hook on a long chain.');
    expect(html).not.toContain(WEAPONS.sword.description);
    expect(html).toContain('Own techniques: Pull and Kick, Red Whirl, Storm Rise, Diving Hook.');
  });

  it('offers every take of the voices in the sound test', () => {
    const html = soundTestHtml();
    expect(html).toContain('Scream 5');
    expect(html).toContain('data-snd="voiceBossKo"');
  });
});
