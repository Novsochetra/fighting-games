import { describe, expect, it } from 'vitest';
import { weaponButtonLabel } from '../../../src/ui/menus/menu-text.js';

const holding = (hero, id) => ({ settings: { hero }, player: { weapon: { id } } });

describe('the weapon button of the pause menu', () => {
  it('names the weapon in his hands', () => {
    expect(weaponButtonLabel(holding('moss', 'sword'))).toBe('Weapon: Sword');
    expect(weaponButtonLabel(holding('moss', 'spear'))).toBe('Weapon: Spear');
  });

  it("names a hero's own weapon by its own name", () => {
    expect(weaponButtonLabel(holding('redstorm', 'sword'))).toBe('Weapon: Hook');
  });
});
