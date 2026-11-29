// the last pings, a few seconds of them, so a hitch shows as the worst and passes off again
const SAMPLES = 10;

const half = (trip) => Math.round(trip / 2);

// how late a phone's presses come on a direct link: a ping goes out with the game's time and comes
// straight back, and half of its trip is the way a press takes
export function createLagMeter() {
  const trips = [];

  return {
    heard(sentAt, now) {
      const trip = now - sentAt;
      if (trip < 0) {
        return;
      }

      trips.push(trip);
      if (trips.length > SAMPLES) {
        trips.shift();
      }
    },

    clear: () => trips.splice(0),

    reading() {
      if (!trips.length) {
        return null;
      }

      const sorted = [...trips].sort((shorter, longer) => shorter - longer);

      return {
        usual: half(sorted[Math.floor(sorted.length / 2)]),
        worst: half(sorted[sorted.length - 1]),
      };
    },
  };
}
