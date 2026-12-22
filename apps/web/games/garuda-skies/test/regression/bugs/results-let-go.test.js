import { expect, it, vi } from 'vitest';
import { FlightKeeper } from '../../../src/app/flight-keeper.js';
import { Controls } from '../../../src/input/controls.js';

// The button's release goes to the results' buttons, so the next flight began with the burner on.
it('starts the next flight with the burner off, though the last one ended with it held', () => {
  const controls = new Controls({ flight: () => null, menu: () => [] });
  controls.mouse.press();
  expect(controls.flight(1).burner).toBe(true);

  const app = { controls, go: vi.fn(), isFlying: () => true };
  const keeper = new FlightKeeper(app);
  keeper.now = { watch: { overFor: 60 } };
  keeper.watchTheEnd();
  controls.reset();

  expect(app.go).toHaveBeenCalledWith('results');
  expect(controls.flight(0.02).burner).toBe(false);
});
