import { TAU, approach, smooth, turnBetween } from '../lib/scalar.js';

// How the views lag behind the jet: each follows at its own pace, which is what gives speed weight.
export const createLag = (jet) => ({
  heading: jet.heading,
  pitch: 0,
  bank: 0,
  back: 24,
  leadX: 0,
  leadZ: 0,
  lift: 0,
  skim: 0,
  side: 0,
  widen: 0,
});

export function followJet(lag, jet, { seconds, isWatching }) {
  const ease = (name, value, rate) => {
    lag[name] = approach(lag[name], value, rate, seconds);
  };
  const lead = (jet.speed - 120) * 0.16;

  ease('lift', isWatching ? 1 : 0, 1.6);
  ease('skim', jet.overWater ? 1 - smooth(14, 40, jet.y) : 0, 1.5);
  lag.heading += turnBetween(lag.heading, jet.heading) * (1 - Math.exp(-4.6 * seconds));
  lag.heading %= TAU;
  ease('pitch', jet.pitch, 4.4);
  ease('bank', jet.bank, 3.4);
  ease('back', 23 + jet.burner * 6.5, 2.6);
  ease('side', jet.turnRate * 3.2, 2.6);
  ease('widen', jet.burner, 3.2);
  ease('leadX', Math.sin(jet.heading) * lead, 1.4);
  ease('leadZ', Math.cos(jet.heading) * lead, 1.4);
}
