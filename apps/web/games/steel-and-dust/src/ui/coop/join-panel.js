// Player 2's way in waits as long as its panel is open; backing out of it gives up the seat
export function createJoinPanel({ seat }) {
  return {
    build() {},

    leave() {
      if (seat.waiting) {
        seat.leave();
      }
    },
  };
}
