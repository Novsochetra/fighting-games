import { describe, expect, it } from 'vitest';
import { shortcutFor, situationOf } from '../../../src/input/shortcuts.js';

const onGround = (ground) => situationOf({ mode: 'ground', ground, isBorn: true });
const press = (code, situation, isPanelOpen = false) =>
  shortcutFor(code, { situation, isPanelOpen });

describe('what the player is doing', () => {
  it('is told on the ground by the jetpack first, then the water', () => {
    expect(onGround({})).toBe('walk');
    expect(onGround({ swim: true })).toBe('swim');
    expect(onGround({ swim: true, fly: true })).toBe('fly');
  });

  it('is early until there are planets to look at', () => {
    expect(situationOf({ mode: 'cosmic', isBorn: false })).toBe('early');
    expect(situationOf({ mode: 'orbit', isBorn: false })).toBe('early');
    expect(situationOf({ mode: 'orbit', isBorn: true })).toBe('orbit');
  });

  it('is at a lone star when there is nowhere to land', () => {
    expect(situationOf({ mode: 'orbit', isBorn: true, isStarAlone: true })).toBe('star');
    expect(situationOf({ mode: 'orbit', isBorn: false, isStarAlone: true })).toBe('early');
    expect(situationOf({ mode: 'map', isBorn: true, isStarAlone: true })).toBe('map');
  });

  it('is taking a photo wherever photo mode opens', () => {
    expect(situationOf({ mode: 'ground', ground: { fly: true }, isPhotoOpen: true })).toBe('photo');
    expect(situationOf({ mode: 'map', isPhotoOpen: true })).toBe('photo');
  });

  it('is sailing in open space too', () => {
    expect(situationOf({ mode: 'deep', isBorn: false })).toBe('ship');
  });
});

describe('the shortcut of a key', () => {
  it('changes with what the player is doing', () => {
    expect(press('KeyT', 'walk')).toEqual({ command: 'takeOff' });
    expect(press('KeyT', 'orbit')).toEqual({ command: 'land' });
    expect(press('KeyT', 'map')).toBeNull();
    expect(press('KeyG', 'star')).toEqual({ command: 'ship' });
    expect(press('KeyG', 'map')).toEqual({ command: 'ship' });
    expect(press('KeyW', 'orbit')).toEqual({ command: 'board' });
    expect(press('KeyW', 'map')).toBeNull();
  });

  it('keeps Space for jumping and rising on the ground', () => {
    expect(press('Space', 'walk')).toBeNull();
    expect(press('Space', 'swim')).toBeNull();
    expect(press('Space', 'orbit')).toEqual({ command: 'play' });
  });

  it('picks a planet by its number, or a tab while the panel is open', () => {
    expect(press('Digit3', 'orbit')).toEqual({ command: 'world', number: 3 });
    expect(press('Digit3', 'orbit', true)).toEqual({ command: 'tab', number: 3 });
    expect(press('Digit3', 'walk', true)).toEqual({ command: 'tab', number: 3 });
    expect(press('Digit3', 'walk')).toBeNull();
    expect(press('Digit0', 'orbit')).toBeNull();
  });

  it('leaves the keys that move the astronaut alone', () => {
    const moving = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'KeyE', 'KeyX', 'KeyQ', 'KeyR', 'ShiftLeft'];

    expect(moving.filter((code) => press(code, 'swim') || press(code, 'fly'))).toEqual([]);
    expect(press('KeyE', 'walk')).toEqual({ command: 'study' });
  });

  it('starts the jetpack with Space twice, on foot only', () => {
    const twice = (situation) => shortcutFor('Space', { situation, isTwice: true });

    expect(twice('walk')).toEqual({ command: 'fly' });
    expect(twice('fly')).toBeNull();
    expect(twice('swim')).toBeNull();
  });

  it('opens photo mode anywhere, where only the keys of a camera work', () => {
    expect(['walk', 'fly', 'ship', 'map'].map((place) => press('KeyC', place))).toEqual(
      Array(4).fill({ command: 'photo' }),
    );
    expect(press('KeyC', 'photo')).toEqual({ command: 'photo' });
    expect(press('Space', 'photo')).toEqual({ command: 'shoot' });
    expect(
      ['KeyT', 'KeyF', 'KeyM', 'KeyP', 'Digit1'].filter((code) => press(code, 'photo')),
    ).toEqual([]);
  });

  it('only closes the guide while the guide is open', () => {
    const reading = (code) =>
      shortcutFor(code, { situation: 'walk', isGuideOpen: true, isTwice: true });

    expect(reading('KeyK')).toEqual({ command: 'guide' });
    expect(['KeyT', 'KeyF', 'Space', 'Escape'].filter(reading)).toEqual([]);
  });
});
