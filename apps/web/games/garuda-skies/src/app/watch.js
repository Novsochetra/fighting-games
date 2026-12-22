import { watchPose } from '../cameras/poses.js';
import { offsetBetween } from '../lib/wrapped.js';
import { drawnSpot, spotOf } from '../sim/jet.js';

const FALL_SECONDS = 3.6;
const END_AFTER = 1.6;

export class Watch {
  constructor(flight) {
    Object.assign(this, { flight, fallenFor: 0, overFor: 0 });
  }

  update(seconds) {
    const { match, you } = this.flight;
    this.fallenFor = you.alive ? 0 : this.fallenFor + seconds;
    this.overFor += match.phase === 'over' ? seconds : 0;
  }

  isEnding() {
    return this.overFor > END_AFTER;
  }

  fallPose() {
    const { match, you, seatOf } = this.flight;
    const killer = seatOf(you.lastHitBy);
    const spot = drawnSpot(you.jet);
    const offset = killer?.alive ? offsetBetween(spot, spotOf(killer.jet)) : null;
    const target = offset && spot.map((value, i) => value + offset[i]);

    return watchPose(spot, target, match.time);
  }

  pose() {
    const { cameras, match, you, seatOf } = this.flight;
    if (this.isEnding()) {
      return watchPose(drawnSpot((seatOf(match.winner) ?? you).jet), null, match.time);
    }

    const isDown = !you.alive && this.fallenFor < FALL_SECONDS;

    return isDown ? this.fallPose() : cameras.pose(match.time);
  }

  presence() {
    const { cameras, you } = this.flight;

    return you.alive && !this.isEnding() ? cameras.presence('cockpit') : 0;
  }
}
