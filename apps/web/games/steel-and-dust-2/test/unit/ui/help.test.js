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
    const html = movesHtml({ weaponId: 'spear', heroId: 'moss', touch: false });
    expect(html).toContain('Cyclone');
    expect(html).toContain('Pulls in');
    expect(html).toContain('Breaks after <b>40 hits</b>');
    expect(html).toContain('Thornwood Requiem');
  });

  it("shows the chosen Shade's style, signatures and ultimate", () => {
    const blue = movesHtml({ weaponId: 'sword', heroId: 'blue', touch: false });
    expect(blue).toContain('Blue Shade: Frost Iai.');
    expect(blue).toContain('Freezes');
    expect(blue).toContain('Absolute Zero');
    const firefly = movesHtml({ weaponId: 'fists', heroId: 'firefly', touch: false });
    expect(firefly).toContain('Fireflies');
    expect(firefly).toContain('Swarm Nova');
    expect(firefly).not.toContain('Thornwood Requiem');
    const ember = movesHtml({ weaponId: 'spear', heroId: 'ember', touch: false });
    expect(ember).toContain('Ember Shade: Wildfire.');
    expect(ember).toContain('Flame pillars');
    expect(ember).toContain('Burns');
    expect(ember).toContain('Phoenix Pyre');
    expect(ember).toContain('Own techniques on every weapon: Cinder Sweep, Flame Wall');
  });

  it("lists the chosen Shade's four techniques with their inputs", () => {
    const blue = movesHtml({ weaponId: 'axe', heroId: 'blue', touch: false });
    expect(blue).toContain('Own techniques on every weapon: Hoarfrost Draw, Winter Edge');
    expect(blue).toContain(
      '<td><kbd class="k">K</kbd> <kbd class="k">K</kbd> <kbd class="k">K</kbd> <kbd class="k">J</kbd></td><td>Shatterpoint</td>',
    );
    expect(blue).toContain('Shatters ice');
    const moss = movesHtml({ weaponId: 'axe', heroId: 'moss', touch: true });
    expect(moss).toContain(
      'Air <kbd class="k">HEAVY</kbd> <kbd class="k">ATTACK</kbd></td><td>Seedfall',
    );
    expect(moss.match(/Shade technique/g)).toHaveLength(4);
  });

  it("shows a bare-handed hero's own moves and combos, whatever weapon was picked", () => {
    const help = { heroId: 'breakspin', touch: false };
    const html = movesHtml({ ...help, weaponId: 'axe' });
    expect(html).toBe(movesHtml({ ...help, weaponId: 'fists' }));
    expect(html).not.toContain('id="wTabs"');
    expect(html).toContain('Own techniques: Side Kick, ');
    expect(html).toContain('Axe Kick, Windmill, then Flying Kick with a fire shadow behind it');
    expect(html).toContain(WEAPONS.fists.description);
    expect(html).not.toContain(WEAPONS.fists.tryCombos[0]);
  });

  it('names the weapon a hero has of his own, not the one his moves grew from', () => {
    const html = movesHtml({ heroId: 'redstorm', weaponId: 'axe', touch: false });
    expect(html).not.toContain('id="wTabs"');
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
