import { describe, expect, it } from 'vitest';
import { closeTarget } from '../../../src/hud/close-target.js';

describe('what Escape closes', () => {
  it('is what lies on top: the card, the panel, the facts, then the map', () => {
    expect(closeTarget({ hasCard: true, isPanelOpen: true, mode: 'map' })).toBe('card');
    expect(closeTarget({ hasCard: false, isPanelOpen: true, mode: 'map' })).toBe('panel');
    expect(closeTarget({ hasInfo: true, mode: 'map' })).toBe('info');
    expect(closeTarget({ hasCard: false, isPanelOpen: false, mode: 'map' })).toBe('map');
    expect(closeTarget({ hasCard: false, isPanelOpen: false, mode: 'ground' })).toBeNull();
  });
});
