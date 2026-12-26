import { describe, expect, it, vi } from 'vitest';
import { Quaternion, Vector3 } from '../../src/vendor/three/three.module.min.js';
import { Game } from '../../src/view/game.js';
import { LandingDust } from '../../src/view/landing-dust.js';
import { flat, FRAME, framesOf, WAYS_DOWN } from '../support/landing-world.js';

const turnsBetween = (frames, quatOf) =>
  frames.slice(1).map((frame, i) => quatOf(frame).angleTo(quatOf(frames[i])) / FRAME);

describe.each(WAYS_DOWN)('a landing from %s', (_, way) => {
  const frames = framesOf(way);

  it('begins with no jump of the camera', () => {
    const [{ ship, camera }] = frames;
    const offset = camera.pos.clone().sub(ship.at);

    expect(offset.distanceTo(way.first.offset)).toBeLessThan(0.5);
    expect(camera.quat.angleTo(way.first.quat)).toBeLessThan(0.05);
  });

  it('turns the ship and the camera without a jerk', () => {
    expect(Math.max(...turnsBetween(frames, ({ camera }) => camera.quat))).toBeLessThan(4.5);
    expect(Math.max(...turnsBetween(frames, ({ ship }) => ship.quat))).toBeLessThan(5);
  });

  it('ends on its legs, where the ship stands, with the camera at the astronaut', () => {
    const { ship, camera, isDown, engines } = frames.at(-1);

    expect(isDown).toBe(true);
    expect(ship.at.distanceTo(way.pad.at)).toBeLessThan(0.01);
    expect(ship.quat.angleTo(way.pad.quat)).toBeLessThan(0.01);
    expect(camera.pos.distanceTo(way.last.pos)).toBeLessThan(0.01);
    expect(camera.quat.angleTo(way.last.quat)).toBeLessThan(0.01);
    expect(engines).toMatchObject({ gear: 1 });
  });

  it('never goes into the ground, and touches it softly', () => {
    frames.forEach(({ ship, camera }) => {
      expect(ship.at.length()).toBeGreaterThan(way.ground(ship.at.clone().normalize()) + 2.6);
      expect(camera.pos.length()).toBeGreaterThan(way.ground(camera.pos.clone().normalize()) + 2);
    });

    const [before, last] = frames.slice(-2);
    expect(before.ship.at.distanceTo(last.ship.at) / FRAME).toBeLessThan(0.5);
  });

  it('is over in a few seconds, with dust only near the ground', () => {
    expect(frames.length * FRAME).toBeLessThan(8);
    expect(frames[0].dust).toBe(0);
    expect(frames.at(-1).dust).toBe(1);
  });
});

function gameInFlight(steps) {
  const game = Object.create(Game.prototype);
  const stand = new Vector3(8, 1601.7, 0);
  const pose = {
    ship: { at: new Vector3(0, 1602.7, 0), quat: new Quaternion() },
    camera: { pos: new Vector3(0, 1605, 20), quat: new Quaternion() },
    engines: { gear: 1 },
    rush: 0,
    dust: 1,
  };

  return Object.assign(game, {
    mode: 'flight',
    flight: { step: () => ({ ...pose, isDown: steps.shift() }) },
    ship: { put: vi.fn(), update: vi.fn() },
    pos: new Vector3(),
    quat: new Quaternion(),
    planets: [{}],
    focus: 0,
    planetRot: () => new Quaternion(),
    blowDust: vi.fn(),
    ground: { goal: null },
    stand,
    onLanded: vi.fn(),
  });
}

describe('the game after a landing', () => {
  it('gives the player the astronaut once the ship is down, who walks out from under it', () => {
    const game = gameInFlight([false, true]);

    game.comeDown(FRAME);
    expect([game.mode, game.onLanded.mock.calls.length]).toEqual(['flight', 0]);

    game.comeDown(FRAME);
    expect([game.mode, game.flight]).toEqual(['ground', null]);
    expect(game.ground.goal.distanceTo(game.stand)).toBe(0);
    expect(game.onLanded).toHaveBeenCalledTimes(1);
  });
});

describe('the dust of a landing', () => {
  const blown = (dust, wanted, sunUp) => {
    for (let i = 0; i < 240; i++) {
      dust.update(FRAME, { wanted, time: i, pixels: 900, sun: new Vector3(2, 2, 2), sunUp });
    }

    return dust.mesh.material.uniforms.uColor.value.x;
  };

  it('blows while the engines push, settles after, and is dark at night', () => {
    const dust = new LandingDust();
    dust.lieAt(new Vector3(0, flat(), 0), new Quaternion(), false);

    const byDay = blown(dust, 1, 1);
    expect(dust.mesh.visible).toBe(true);

    const atNight = blown(dust, 0, -1);
    expect(dust.mesh.visible).toBe(false);
    expect(atNight).toBeLessThan(byDay / 5);
  });
});
