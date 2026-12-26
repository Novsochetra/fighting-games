// a shoal that goes along with the raft of a gallop (`aboard`) counts its places from the raft: it races on
// to the right as fast as the water goes by, and once the raft has landed it turns back to the open lake
const SETS_OFF = { ticks: 65, pace: 1.3 };

export const racing = (game) => game.gallop?.run.speed ?? 0;

export const isRidden = (game) => {
  const run = game.gallop?.run;

  return Boolean(run) && run.way > 0 && run.speed === 0;
};

export function asideAfter(parted) {
  const { ticks, pace } = SETS_OFF;
  const slow = Math.min(parted, ticks);

  return (slow * slow * pace) / (2 * ticks) + Math.max(0, parted - ticks) * pace;
}
