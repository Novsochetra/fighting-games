const REFILL_SECONDS = 8;
const RELIGHT_AT = 0.18;

// A dry tank must refill a little before it lights again, or the flame would stutter.
export function burnBoost(seat, wanted, seconds) {
  const lit = wanted && !seat.boostSpent && seat.boost > 0;

  if (lit) {
    seat.boost = Math.max(0, seat.boost - seconds / seat.aircraft.fight.boost);
    seat.boostSpent = seat.boost === 0;
  } else {
    seat.boost = Math.min(1, seat.boost + seconds / REFILL_SECONDS);
    seat.boostSpent = seat.boostSpent && seat.boost < RELIGHT_AT;
  }

  return lit;
}
