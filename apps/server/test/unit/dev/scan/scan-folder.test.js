import { mkdtemp, readdir, readFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { writeScan } from '../../../../src/dev/scan/scan-folder.js';

const HEAD = { scene: 'phnomDa', zones: [{ id: '0' }, { id: '1' }] };
const shot = (zone, x, png = 'old') => ({ zone, kind: 'full', x, y: 0, png: Buffer.from(png) });

let folder;

beforeEach(async () => (folder = await mkdtemp(path.join(tmpdir(), 'scan-'))));
afterEach(() => rm(folder, { recursive: true, force: true }));

describe('writing a scan', () => {
  it('names each picture by its place and keeps the bytes out of scan.json', async () => {
    const scan = await writeScan(folder, { head: HEAD, shots: [shot('0', 320)] });

    expect(scan.shots).toEqual([
      { file: 'shots/0_320_0_full.png', zone: '0', kind: 'full', x: 320, y: 0 },
    ]);
    expect(JSON.parse(await readFile(path.join(folder, 'scan.json'), 'utf8'))).toEqual(scan);
  });

  it('puts a zone scanned again in place of its former pictures and keeps the other zones', async () => {
    await writeScan(folder, { head: HEAD, shots: [shot('0', 0), shot('1', 400), shot('1', 720)] });
    const scan = await writeScan(folder, { head: HEAD, shots: [shot('1', 500, 'new')] });

    expect(scan.shots.map(({ file }) => file)).toEqual([
      'shots/0_0_0_full.png',
      'shots/1_500_0_full.png',
    ]);
    expect((await readdir(path.join(folder, 'shots'))).toSorted()).toEqual([
      '0_0_0_full.png',
      '1_500_0_full.png',
    ]);
  });

  it('drops the pictures of a zone the mission no longer has', async () => {
    await writeScan(folder, { head: HEAD, shots: [shot('0', 0), shot('1', 400)] });
    const head = { ...HEAD, zones: [{ id: '0' }] };
    const scan = await writeScan(folder, { head, shots: [shot('0', 0)] });

    expect(scan.shots).toHaveLength(1);
  });
});
