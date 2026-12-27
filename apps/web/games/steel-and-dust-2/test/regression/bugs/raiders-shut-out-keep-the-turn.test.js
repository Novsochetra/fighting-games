import { describe, expect, it } from 'vitest';
import { passTurnOn } from '../../../src/sim/brains/enemy/pass-turn.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { stand } from '../../support/ride-game.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { tick } from '../../../src/sim/tick.js';

// past the gate the bank goes on level with the dike's roof, 56 over the hall beneath it
const PAST_THE_GATE = 1140;
const IN_THE_HALL = 1072;

function onTheRoad() {
  const { game, zone } = openZone(zoneOf('road'));
  tick(game);
  game.fighters = [game.player];
  Object.assign(game.stage, { waveIndex: 0 });
  game.arena = { left: zone.left, right: zone.right };
  game.camera.x = zone.right - 384;
  stand(game, game.player, zone.left + PAST_THE_GATE);

  return { game, zone };
}

// one who has his turn is on his way to the hero
const raiderAt = (game, { kind = 'grunt', x, y }) => {
  const raider = spawnRaiderAt(game, kind, { x, y: y ?? game.player.y });
  Object.assign(raider, { hasToken: true, state: 'walk' });
  Object.assign(raider.ai, { cooldown: 0 });

  return raider;
};

function hold(game, raider, ticks) {
  for (let i = 0; i < ticks && raider.hasToken; i++) {
    passTurnOn(game, raider);
  }

  return raider.hasToken;
}

describe('raiders who cannot come to the hero', () => {
  it('leap up through the roof that leads on to the bank he stands on', () => {
    const { game, zone } = onTheRoad();
    game.fences.forEach((fence) => Object.assign(fence, { hits: 3 }));
    const raider = raiderAt(game, { x: zone.left + IN_THE_HALL, y: 168 });

    let blows = 0;
    for (let i = 0; i < 900; i++) {
      tick(game);
      blows += game.player.hp < game.player.maxHp ? 1 : 0;
      game.player.hp = game.player.maxHp;
    }

    expect(raider.y).toBe(game.player.y);
    expect(blows).toBeGreaterThan(0);
  });

  it('give up their turn to strike when they are kept on another level', () => {
    const { game, zone } = onTheRoad();
    const raider = raiderAt(game, { x: zone.left + IN_THE_HALL, y: 168 });
    expect(hold(game, raider, 400)).toBe(true);
    expect(hold(game, raider, 100)).toBe(false);
  });

  it('give it up behind a gate nobody has broken', () => {
    const { game } = onTheRoad();
    const gate = game.fences.find(({ look }) => look === 'gate');
    const raider = raiderAt(game, { x: gate.x - 12 });
    expect(hold(game, raider, 500)).toBe(false);
  });

  it('give it up behind the back of one who waits for his own', () => {
    const { game } = onTheRoad();
    const raider = raiderAt(game, { x: game.player.x - 5 });
    raiderAt(game, { x: game.player.x }).hasToken = false;
    raider.x = game.player.x - 10;
    raider.facing = 1;
    game.fences.forEach((fence) => Object.assign(fence, { hits: 3 }));
    expect(hold(game, raider, 500)).toBe(false);
  });

  it('give it up sooner when they only stand there, out of reach of him', () => {
    const { game } = onTheRoad();
    game.fences.forEach((fence) => Object.assign(fence, { hits: 3 }));
    const raider = raiderAt(game, { x: game.player.x - 60 });
    raider.state = 'idle';
    expect(hold(game, raider, 140)).toBe(true);
    expect(hold(game, raider, 20)).toBe(false);
  });

  it('keep it as long as the way to him is open', () => {
    const { game } = onTheRoad();
    game.fences.forEach((fence) => Object.assign(fence, { hits: 3 }));
    const raider = raiderAt(game, { x: game.player.x - 30 });
    expect(hold(game, raider, 1000)).toBe(true);
  });
});
