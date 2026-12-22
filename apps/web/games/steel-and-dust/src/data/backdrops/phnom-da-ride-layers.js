const FRAMES = [0, 1, 2, 3];

// a picture of the rides' own that plays, and one of the mission's water and fire
export const playing = (name, period = 5) => ({
  name: `ride/${name}-0`,
  frames: FRAMES.map((frame) => `ride/${name}-${frame}`),
  period,
});

export const playingFx = (name, period = 5) => ({
  name: `fx/${name}-0`,
  frames: FRAMES.map((frame) => `fx/${name}-${frame}`),
  period,
});

// a layer set `across` from the middle of the deck, which stands on the screen's column `deck` as
// the ride arrives and carries it along on its way across the screen
export const byDeck = (deck) => (across, piece) => ({ ...piece, x: deck + across, drifts: 1 });

// what hides the foot of the zone ahead lies `over` rows above that line, so for the `last` rows of the
// way up it goes on faster than the wall and is under the screen's foot as the ride ends
export const sinking = ({ travel, last, over }) => {
  const turns = 1 - last / travel;
  const faster = over / last;

  return ({ from = 0, parallax = 1, ...piece }) => [
    { ...piece, from, parallax, fade: [-1, 0, turns, turns] },
    {
      ...piece,
      from: from + Math.round((travel - last) * faster),
      parallax: parallax + faster,
      fade: [turns, turns, 2, 3],
    },
  ];
};
