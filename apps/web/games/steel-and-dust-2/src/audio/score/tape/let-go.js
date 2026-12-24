const sourceOf = ({ _sounds: sounds }, id) =>
  sounds.find(({ _id }) => _id === id)?._node.bufferSource;

// Safari keeps a source that was started, and the whole song in it, until it has ended, and it only
// ends while it is connected. Howler would disconnect it as it is stopped, so this does it after
export function letGoWhenEnded(howl, id, whenGone = () => {}) {
  const source = sourceOf(howl, id);
  if (!source) {
    whenGone();

    return;
  }

  source.onended = () => {
    source.disconnect();
    whenGone();
  };
}
