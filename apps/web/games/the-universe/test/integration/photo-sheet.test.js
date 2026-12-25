// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { createPhotoSheet } from '../../src/photo/photo-sheet.js';

const PAGE = readFileSync(join(import.meta.dirname, '../../index.html'), 'utf8');
const ADDRESS = 'blob:photo';
const file = new File(['photo'], 'the-universe-ellalon-4k.jpg', { type: 'image/jpeg' });
const find = (id) => document.getElementById(id);
const note = () => find('shotNote').textContent;

class ClipboardItem {
  constructor(parts) {
    this.parts = parts;
  }
}

function fakeBrowser(changes) {
  return {
    document,
    ClipboardItem,
    URL: { createObjectURL: () => ADDRESS, revokeObjectURL: vi.fn() },
    navigator: {
      canShare: () => true,
      share: vi.fn(async () => {}),
      clipboard: { write: vi.fn(async () => {}) },
    },
    ...changes,
  };
}

function showPhoto(browser) {
  const asPng = vi.fn(async () => new Blob(['png'], { type: 'image/png' }));
  createPhotoSheet({ find, window: browser, asPng }).show({
    file,
    place: 'Ellalon',
    width: 3840,
    height: 2160,
  });
}

async function press(id) {
  find(id).click();
  await vi.waitFor(() => expect(note()).not.toBe('Copying'));
}

beforeEach(() => {
  document.body.innerHTML = PAGE.match(/<dialog id="shot"[\s\S]*?<\/dialog>/)[0];
});

describe('sharing a photo', () => {
  it('hands over the file with the place it shows', async () => {
    const browser = fakeBrowser();
    showPhoto(browser);
    await press('shotShare');

    expect(browser.navigator.share).toHaveBeenCalledWith({
      files: [file],
      text: expect.stringContaining('Ellalon'),
    });
  });

  it('says nothing when the player changes their mind', async () => {
    const browser = fakeBrowser();
    browser.navigator.share.mockRejectedValue(new DOMException('closed', 'AbortError'));
    showPhoto(browser);
    await press('shotShare');

    expect(note()).toBe('');
  });

  it('says to save the photo when it fails', async () => {
    const browser = fakeBrowser();
    browser.navigator.share.mockRejectedValue(new DOMException('no', 'NotAllowedError'));
    showPhoto(browser);
    find('shotShare').click();

    await vi.waitFor(() => expect(note()).toContain('Save the photo instead'));
  });
});

describe('copying a photo', () => {
  it('puts it on the clipboard as a PNG, and says so', async () => {
    const browser = fakeBrowser();
    showPhoto(browser);
    await press('shotCopy');

    const [[item]] = browser.navigator.clipboard.write.mock.calls[0];
    expect((await item.parts['image/png']).type).toBe('image/png');
    expect(note()).toContain('Copied');
  });

  it('says to save the photo when it fails', async () => {
    const browser = fakeBrowser();
    browser.navigator.clipboard.write.mockRejectedValue(new Error('no'));
    showPhoto(browser);
    await press('shotCopy');

    expect(note()).toContain('Save the photo instead');
  });
});

describe('the photo sheet', () => {
  it('saves the photo under its own name', () => {
    const clicked = vi.spyOn(HTMLAnchorElement.prototype, 'click').mockImplementation(() => {});
    showPhoto(fakeBrowser());
    find('shotSave').click();

    const [link] = clicked.mock.contexts;
    expect(link.download).toBe(file.name);
    expect(link.href).toBe(ADDRESS);
    clicked.mockRestore();
  });

  it('offers only what the browser can do', () => {
    showPhoto(fakeBrowser());
    expect([find('shotShare').hidden, find('shotCopy').hidden]).toEqual([false, false]);

    find('shotClose').click();
    showPhoto(fakeBrowser({ navigator: {} }));
    expect([find('shotShare').hidden, find('shotCopy').hidden]).toEqual([true, true]);
  });

  it('lets go of the photo as it closes', () => {
    const browser = fakeBrowser();
    showPhoto(browser);
    find('shotClose').click();

    expect(browser.URL.revokeObjectURL).toHaveBeenCalledWith(ADDRESS);
    expect(find('shotPicture').hasAttribute('src')).toBe(false);
  });
});
