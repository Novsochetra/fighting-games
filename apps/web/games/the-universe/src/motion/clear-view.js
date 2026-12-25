const STEPS = 20;
const TOUCHING = 0.4;
const GENTLE = 0.3;

// a gentle slope only lifts the camera, but beside a cliff it comes in close, as it would else look
// out from the top or from inside the stone
export function clearShare(eyes, camera, landAt) {
  const level = Math.hypot(...eyes);
  const long = Math.hypot(...eyes.map((part, axis) => camera[axis] - part));

  for (let i = 1; i <= STEPS; i++) {
    const share = i / STEPS;
    const spot = eyes.map((part, axis) => part + (camera[axis] - part) * share);
    const liftable = level + GENTLE * share * long;
    if (landAt(spot) > Math.max(Math.hypot(...spot), liftable) + TOUCHING) {
      return (i - 1) / STEPS;
    }
  }

  return 1;
}
