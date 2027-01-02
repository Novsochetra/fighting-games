import { sendNote } from '../../../tour/src/notes/send-note.js';

const LONGEST_TITLE = 90;

const firstLine = (words) => words.split('\n')[0].slice(0, LONGEST_TITLE);

// what whoever fixes it needs to see the same frame again
export function noteOf({ words, boss, scene, at, told, address }) {
  return {
    title: `Boss note: ${firstLine(words)} (${boss}, ${scene.name}, frame ${at + 1})`,
    description: [
      words,
      '',
      `**Scene:** ${scene.name} (\`${scene.id}\`), frame ${at + 1}`,
      `**In it:** ${told}`,
      `**See it:** ${address}`,
    ].join('\n'),
  };
}

export function wireNote(parts, save) {
  parts.form.addEventListener('submit', (event) => {
    event.preventDefault();
    save(parts.words.value.trim());
  });
  parts.words.addEventListener('keydown', (event) => {
    if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
      event.preventDefault();
      parts.form.requestSubmit();
    }
  });
}

export async function saveNote(win, note, canvas) {
  const ask = (...request) => win.fetch(...request);
  const result = await sendNote(ask, { ...note, picture: canvas.toDataURL('image/png') });

  return result.saved
    ? { saved: true, words: `Saved as ${result.key}.` }
    : { saved: false, words: result.message };
}
