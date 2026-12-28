// shapes of light are worked out a pixel at a time and laid as level runs of one tone, so they are whole
// pixels with hard steps between their tones, and never a smooth gradient

// the runs of a square `reach` pixels out from its middle: `toneAt(x, y)` gives a tone's number or null
export function toneRuns(reach, toneAt) {
  const runs = [];
  for (let y = -reach; y <= reach; y++) {
    let run = null;
    for (let x = -reach; x <= reach; x++) {
      const tone = toneAt(x, y);
      if (run && run.tone === tone) {
        run.width++;
      } else {
        run = tone === null ? null : { x, y, width: 1, tone };
        runs.push(...(run ? [run] : []));
      }
    }
  }

  return runs;
}

function paintRuns(context, runs, { tones, x = 0, y = 0, alpha = 1 }) {
  for (const run of runs) {
    const [color, cover = 1] = tones[run.tone];
    context.globalAlpha = cover * alpha;
    context.fillStyle = color;
    context.fillRect(x + run.x, y + run.y, run.width, 1);
  }

  context.globalAlpha = 1;
}

// a shape laid once on a canvas of its own, its middle in the canvas's middle pixel
export function bakeRuns(createCanvas, runs, { reach, tones }) {
  const canvas = createCanvas(reach * 2 + 1, reach * 2 + 1);
  paintRuns(canvas.getContext('2d'), runs, { tones, x: reach, y: reach });

  return canvas;
}

export const drawCentred = (context, picture, { x, y }) =>
  context.drawImage(picture, x - (picture.width >> 1), y - (picture.height >> 1));
