// the raft's waves come by its beats, not by how far up it a hero stands: each once the raft has come
// to the place it is fought at, the last raider is down and it has lain there its while
export function gallopCalls(game, standing) {
  const { gallop, stage } = game;
  const { run, beats, lake } = gallop;
  const beat = beats[run.beat];
  const raft = game.boats.find((boat) => boat.run);

  return (
    standing === 0 &&
    beat.wave === stage.waveIndex + 1 &&
    raft !== undefined &&
    raft.x >= lake.from + beat.to - 1 &&
    run.held >= (beat.calm ?? 0)
  );
}
