// what moves at the Lower Tiers' walk line (frames drawn by concepts/stages/koh-ker/scripts/autotile/
// at_motion.py): the derrick's hook rope swinging and its lantern flickering, the grass under a lip
// and the vines under the tunnel's roof swaying, grit trickling from a scaffold deck now and then
const frames = (names, period) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
});

const swaying = (name, period) =>
  frames(
    [0, 1, 0, 2].map((frame) => `${name}-${frame}`),
    period,
  );

export const KOH_KER_MOTION = {
  derrick: swaying('derrick', 14),
  // the moss under a corbel or a deck hangs from its outline row, not 2 px clear of it
  'tr-hangtuft': { ...swaying('tr-hangtuft', 18), lift: 2 },
  'tr-vine': swaying('tr-vine', 16),
  grit: frames(
    [0, 1, 2, 3, 4, 5].map((frame) => `grit-${frame}`).concat(Array(10).fill('grit-none')),
    5,
  ),
};
