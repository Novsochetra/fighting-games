// painted light as the recording canvas logs it: each piece by its name, its dark edge beside it
export function fakeFx(names, size = { width: 12, height: 24 }) {
  const piece = (name) => ({
    ready: true,
    image: { ...size, recordingId: () => name },
    edge: { recordingId: () => `${name}-edge` },
  });

  return Object.fromEntries(names.map((name) => [name, piece(name)]));
}

export const drawnPieces = (log) =>
  log.filter((call) => call.startsWith('drawImage(')).map((call) => call.slice(10).split(',')[0]);
