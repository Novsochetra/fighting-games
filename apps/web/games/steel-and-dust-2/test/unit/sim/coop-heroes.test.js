import { describe, expect, it } from 'vitest';
import {
  allHeroesDown,
  heroesOf,
  heroIdOf,
  heroNear,
  inputOf,
  isHero,
  leadHero,
  ultCaster,
} from '../../../src/sim/coop/heroes.js';

const hero = (x, more = {}) => ({ x, state: 'idle', ...more });

function gameWith(player, partner = null) {
  return { player, partner, input: { own: 'player' }, settings: { hero: 'moss' } };
}

describe('the heroes of a run', () => {
  it('is the player alone in a run for one', () => {
    const game = gameWith(hero(100));
    expect(heroesOf(game)).toEqual([game.player]);
    expect(heroNear(game, 900)).toBe(game.player);
    expect(leadHero(game)).toBe(game.player);
    expect(inputOf(game, game.player)).toBe(game.input);
    expect(heroIdOf(game, game.player)).toBe('moss');
  });

  it('sends raiders at the nearer of two heroes still fighting', () => {
    const game = gameWith(hero(100), hero(300, { heroId: 'ember', input: { own: 'partner' } }));
    expect(heroNear(game, 120)).toBe(game.player);
    expect(heroNear(game, 280)).toBe(game.partner);
    expect(heroIdOf(game, game.partner)).toBe('ember');
    expect(inputOf(game, game.partner)).toEqual({ own: 'partner' });
  });

  it('passes over a hero who is down, out or away between roads', () => {
    for (const gone of [{ state: 'ko' }, { out: true }, { away: true }]) {
      const game = gameWith(hero(100), hero(300, gone));
      expect(heroNear(game, 290)).toBe(game.player);
    }

    const game = gameWith(hero(100, { state: 'ko' }), hero(300));
    expect(heroNear(game, 110)).toBe(game.partner);
  });

  it('is all down only when neither hero fights on', () => {
    expect(allHeroesDown(gameWith(hero(0, { state: 'ko' }), hero(0)))).toBe(false);
    expect(allHeroesDown(gameWith(hero(0, { state: 'ko' }), hero(0, { out: true })))).toBe(true);
  });

  it('lets the hero furthest down the road open its zones', () => {
    const game = gameWith(hero(100), hero(300));
    expect(leadHero(game)).toBe(game.partner);
    game.partner.away = true;
    expect(leadHero(game)).toBe(game.player);
  });

  it('tells a hero from a stand-in on their side, and finds whose ultimate runs', () => {
    const game = gameWith(hero(100), hero(300, { state: 'ult' }));
    expect(isHero(game, game.partner)).toBe(true);
    expect(isHero(game, { side: 'player' })).toBe(false);
    expect(isHero({ player: game.player }, undefined)).toBe(false);
    expect(ultCaster(game)).toBe(game.partner);
  });
});
