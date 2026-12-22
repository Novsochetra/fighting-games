// a phone stays lit while it is a pad, and lets go of what it holds as it is put away, or the game
// it plays would see a button held until the phone came back
export function installPadWatch(window, padMode) {
  const { document, navigator } = window;
  const keepLit = () => navigator.wakeLock?.request('screen').catch(() => {});

  keepLit();
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      padMode.pad.releaseAll();
    } else {
      keepLit();
    }
  });
}
