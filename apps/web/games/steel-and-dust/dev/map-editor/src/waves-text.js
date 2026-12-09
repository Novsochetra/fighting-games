// a zone's waves as lines to type: "grunt, knife", or "drop: jackal, jackal" for an ambush
export function wavesToText(waves = []) {
  return waves
    .map(({ kinds, ambush }) => `${ambush ? `${ambush}: ` : ''}${kinds.join(', ')}`)
    .join('\n');
}

function waveOf(line) {
  const [head, rest] = line.includes(':') ? line.split(':') : [null, line];
  const kinds = rest
    .split(',')
    .map((kind) => kind.trim())
    .filter(Boolean);

  return head ? { kinds, ambush: head.trim() } : { kinds };
}

export function wavesFromText(text) {
  return text
    .split('\n')
    .map((line) => line.trim())
    .filter(Boolean)
    .map(waveOf);
}
