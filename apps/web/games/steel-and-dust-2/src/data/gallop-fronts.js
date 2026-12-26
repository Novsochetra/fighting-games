// the dark plants that whip past nearer than the raft, one in the picture at a time (`dress/front-*`,
// np_gallop_passing.py). Each is set by how far the way has gone as it comes in at the screen's right
// edge, so none ever appears or is gone in the picture; the lotus field, where the False Naga is
// looked for, and the last stretch to the island have none
export const FRONTS = {
  every: 820,
  loose: 300,
  first: 260,
  // px for every px of the way
  rate: 1.3,
  quiet: ['lotus', 'island'],
  // each with the row its foot is on, so far under the screen's last that nobody's legs on the raft are
  // hidden behind it
  kinds: [
    { name: 'front-post', y: 234 },
    { name: 'front-cattails', y: 243 },
    { name: 'front-branch', y: 229 },
  ],
};
