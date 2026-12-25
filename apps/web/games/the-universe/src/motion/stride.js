const TREAD_WATER = 2.6;

export function airPose({ isSwimming, isFlying }) {
  if (isSwimming) {
    return 0.35;
  }

  return isFlying ? 1 : 0;
}

export function stridePace(speed, isSwimming) {
  if (speed > 0.2) {
    return 4.2 + speed * 0.95;
  }

  return isSwimming ? TREAD_WATER : 0;
}
