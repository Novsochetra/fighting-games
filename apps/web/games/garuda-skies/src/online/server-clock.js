const KEPT = 8;

// The answer that came back quickest tells the server's clock best.
export function createServerClock(now) {
  const answers = [];
  let offset = 0;

  return {
    now: () => now() + offset,

    setRough: (serverNow) => {
      offset = answers.length ? offset : serverNow - now();
    },

    hear: ({ t: sentAt, now: serverNow }) => {
      const trip = now() - sentAt;
      answers.push({ trip, offset: serverNow + trip / 2 - now() });
      answers.splice(0, answers.length - KEPT);
      offset = answers.reduce((best, answer) => (answer.trip < best.trip ? answer : best)).offset;
    },
  };
}
