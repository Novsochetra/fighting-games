// the big pot of his court is a step as well, this far from the left of his screen and this high
const POT = { at: 150, tall: 24 };

export const ON_POT = {
  hero: POT.at,
  ready: ({ player }) => (player.y -= POT.tall),
};
