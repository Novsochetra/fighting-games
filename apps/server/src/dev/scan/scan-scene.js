import { execFile } from 'node:child_process';
import { withPage } from './chrome.js';
import { scanFolder, writeScan } from './scan-folder.js';

const PNG_START = 'data:image/png;base64,';
const OPEN = 'window.__sceneScan.open';
const TAKE = 'window.__sceneScan.take';

const commitNow = () =>
  new Promise((resolve) => {
    execFile('git', ['rev-parse', 'HEAD'], { cwd: import.meta.dirname }, (error, stdout) =>
      resolve(error ? null : stdout.trim()),
    );
  });

async function takeShots(call, { shots, report }) {
  const taken = [];
  for (const { share, ...shot } of shots) {
    const { png, finer, y } = await call(TAKE, { ...shot, share });
    taken.push({ ...shot, y, finer, png: Buffer.from(png.slice(PNG_START.length), 'base64') });
    report(`Taking pictures: ${taken.length} of ${shots.length}`);
  }

  return taken;
}

export async function scanScene({ address, scansRoot, game, scene, zone = null, report }) {
  report('Opening the game');
  const page = {
    address: `${address}/games/${game}/dev/scan/`,
    isReady: 'Boolean(window.__sceneScan)',
  };

  return withPage(page, async (call) => {
    report('Loading the mission');
    const { zones, shots, data } = await call(OPEN, { scene, zone });
    const taken = await takeShots(call, { shots, report });

    const about = { game, scene, view: 'side', takenAt: new Date().toISOString() };
    const head = { ...about, commit: await commitNow(), ...data, zones };
    const folder = scanFolder(scansRoot, { game, scene });
    const scan = await writeScan(folder, { head, shots: taken });

    return { folder, scan, taken: taken.length };
  });
}
