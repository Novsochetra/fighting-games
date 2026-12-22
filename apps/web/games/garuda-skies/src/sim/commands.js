import { clamp, turnBetween } from '../lib/scalar.js';

const DEAD_ZONE = 0.06;

const curve = (value) => Math.sign(value) * Math.max(0, Math.abs(value) - DEAD_ZONE) ** 1.2 * 1.08;

export function lazyCommand(jet, { time, heading, height }) {
  const target = heading + Math.sin(time * 0.16) * 0.75;

  return {
    turn: clamp(turnBetween(jet.heading, target) * 1.5, -0.5, 0.5),
    pitch: clamp((height + Math.sin(time * 0.11) * 60 - jet.y) * 0.0022, -0.16, 0.2),
    burner: false,
  };
}

export const stickCommand = (stick, burner) => ({
  turn: curve(stick.x),
  pitch: curve(stick.y),
  burner,
});

export function topCommand(jet, aim, { burner, height }) {
  const gap = turnBetween(jet.heading, Math.atan2(aim.x, aim.y));

  return {
    turn: Math.hypot(aim.x, aim.y) < 0.06 ? 0 : clamp(gap * 1.9, -1, 1),
    pitch: clamp((height - jet.y) * 0.003, -0.5, 0.5),
    burner,
  };
}
