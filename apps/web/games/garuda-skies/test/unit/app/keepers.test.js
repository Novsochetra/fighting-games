import { describe, expect, it, vi } from 'vitest';
import { FlightKeeper } from '../../../src/app/flight-keeper.js';
import { RoomKeeper } from '../../../src/app/room-keeper.js';

function flightIn({ screen, room = null }) {
  const controls = { flight: vi.fn(() => ({ actions: [], burner: true, isSteered: true })) };
  const app = { screen, room, controls, menu: {}, isFlying: () => screen === 'flight' };
  const keeper = new FlightKeeper(app);
  keeper.now = { update: vi.fn(), draw: vi.fn(), match: { phase: 'flying' }, watch: {} };
  keeper.run(0.02);

  return keeper.now;
}

describe('a menu over a flight', () => {
  it('stops the clock of an offline match', () => {
    const flight = flightIn({ screen: 'pause' });

    expect(flight.update).not.toHaveBeenCalled();
    expect(flight.draw).toHaveBeenCalled();
  });

  it('takes the player’s hands off a room’s match, which flies on', () => {
    const flight = flightIn({ screen: 'pause', room: {} });
    const [, controls] = flight.update.mock.calls[0];

    expect(controls).toMatchObject({ isSteered: false, burner: false, actions: [] });
  });

  it('flies the player’s own stick in the air', () => {
    const [, controls] = flightIn({ screen: 'flight' }).update.mock.calls[0];

    expect(controls.burner).toBe(true);
  });
});

function roomAt(phase, { screen = 'joining', startsAt = 100 } = {}) {
  const app = {
    screen,
    flights: { now: null },
    worlds: { want: vi.fn(), isReady: () => false },
    go: vi.fn((name) => {
      app.screen = name;
    }),
  };
  const keeper = new RoomKeeper(app);
  keeper.room = { now: { phase, startsAt, settings: { map: 1 } } };
  keeper.update();

  return { app, keeper };
}

describe('a room and the screens', () => {
  it('opens the lobby, over the world the room flies', () => {
    const { app } = roomAt('lobby');

    expect(app.go).toHaveBeenCalledWith('lobby');
    expect(app.worlds.want).toHaveBeenCalledWith('frozen');
  });

  it('waits on the joining screen until the world is drawn', () => {
    const { app, keeper } = roomAt('flying', { screen: 'lobby' });
    keeper.update();

    expect(app.go.mock.calls).toEqual([['joining']]);
  });

  it('takes a latecomer between matches to wait', () => {
    const { app } = roomAt('over', { screen: 'code' });

    expect(app.go).toHaveBeenCalledWith('joining');
  });
});
