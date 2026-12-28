import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createMemory, drive } from '../../../dev/tour/src/autopilot/drive.js';
import { HIVE_TITAN_KIT } from '../../../src/data/enemies/boss-kits/hive-titan.js';
import { PALM } from '../../../src/data/enemies/hive-titan-beats.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { duelWithHiveTitan, sanctuary } from '../../support/hive-titan-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const WRECK_PIECES = 12;
const originalRandom = Math.random;
const LONGEST_FIGHT = 60 * 120;
const LONGEST_OUT_OF_REACH = 60 * 5;
const HERO_REACHES = 34;

const heal = (game) => heroesOf(game).forEach((hero) => (hero.hp = hero.maxHp));

function inReach({ duel, ...boss }) {
  const body = hurtBox(boss);

  return Boolean(body) && body.y + body.height > duel.floor - HERO_REACHES;
}

// the tour's own pilot, who dodges nothing, fights him to the end
function fightItOut(game) {
  const { boss } = game;
  const memory = createMemory();
  const seen = new Set();
  let [ticks, away, longestAway] = [0, 0, 0];
  while (boss.state !== 'ko' && ticks < LONGEST_FIGHT) {
    drive(game, memory, { quickFights: false });
    runTicks(game, 1);
    heal(game);
    ticks++;
    seen.add(boss.state === 'ko' ? 'beaten' : boss.move?.id);
    away = inReach(boss) ? 0 : away + 1;
    longestAway = Math.max(longestAway, away);
  }

  return { ticks, seen, longestAway };
}

describe('the whole fight with the Hive Titan', () => {
  beforeEach(() => {
    Math.random = seededRandom(77);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('can be won by the autopilot, goes through all he does, and never keeps him out of reach', () => {
    const { ticks, seen, longestAway } = fightItOut(duelWithHiveTitan());
    expect(ticks).toBeGreaterThan(60 * 30);
    expect(ticks).toBeLessThan(LONGEST_FIGHT);
    expect(longestAway).toBeLessThan(LONGEST_OUT_OF_REACH);
    const { skills, phaseTwo, ultimate } = HIVE_TITAN_KIT;
    const plain = skills.map(({ move }) => move).filter((move) => seen.has(move));
    expect(plain.length).toBeGreaterThanOrEqual(4);
    expect(seen.has(phaseTwo.opener)).toBe(true);
    expect(seen.has(ultimate.move)).toBe(true);
    expect(Object.values(phaseTwo.swaps).some((move) => seen.has(move))).toBe(true);
    expect(seen.has(undefined)).toBe(false);
  });

  it('calls no raiders: his two hands are enough', () => {
    const game = duelWithHiveTitan();
    game.player.invincible = LONGEST_FIGHT;
    runTicks(game, 1000);
    expect(game.fighters.filter(({ side }) => side === 'enemy')).toEqual([game.boss]);
  });

  it('strikes both heroes of a run for two', () => {
    const game = duelWithHiveTitan({ partner: 'ember' });
    const heroes = heroesOf(game);
    expect(heroes).toHaveLength(2);
    heal(game);
    heroes.forEach((hero, i) => stand(game, hero, sanctuary.left + 150 + i * 8));
    startMove(game, game.boss, 'hiveTitanPalm');
    runTicks(game, PALM.over);
    heroes.forEach((hero) => expect(hero.hp).toBeLessThan(hero.maxHp));
  });

  it('ends with the sun given back, and he bursts into pieces that lie on the terrace', () => {
    const game = duelWithHiveTitan();
    const { boss } = game;
    Object.assign(boss, { hp: 0 });
    knockOut(game, boss, 1);
    const words = [];
    let gaveBack = null;
    for (let i = 0; i < 500; i++) {
      runTicks(game, 1);
      heal(game);
      words.push(game.banner?.text);
      gaveBack ??= game.stage.sunBackAt ? i : null;
    }

    expect(words).toContain('The sun is free');
    expect(gaveBack).not.toBeNull();
    const { face, hands, wreck, floor } = boss.duel;
    expect([face, ...hands].every(({ gone }) => gone)).toBe(true);
    expect(new Set(wreck.map(({ piece }) => piece)).size).toBe(WRECK_PIECES);
    expect(wreck.every(({ lies, y }) => lies && y === floor)).toBe(true);
    expect(boss.yielding.phase).toBe('rest');
    expect(boss.removed).toBeFalsy();
  });
});
