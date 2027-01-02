import { clamp, shareOver } from '../../lib/math.js';

// what the acts of a boss who is always in a move of his own are told by (gravity-warden/play.js, pressure-king/play.js)
export const inside = ({ left, right }, x, margin) => clamp(x, left + margin, right - margin);

// whether an act comes to this beat of it on this tick, however fast he has become
export const passes = ({ last, age }, beat) => last < beat && age >= beat;

export const shareOf = ({ age }, from, to) => shareOver([from, to], age);
