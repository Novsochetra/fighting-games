// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { PhotoMode } from '../../src/photo/photo-mode.js';
import { createPhotoSheet } from '../../src/photo/photo-sheet.js';
import { takePicture } from '../../src/photo/take-picture.js';

vi.mock('../../src/photo/take-picture.js', () => ({ takePicture: vi.fn() }));

const PAGE = readFileSync(join(import.meta.dirname, '../../index.html'), 'utf8');
const find = (id) => document.getElementById(id);
const choices = (id) => [...find(id).children].map(({ textContent }) => textContent);
const pick = (id, name) =>
  [...find(id).children].find(({ textContent }) => textContent === name).click();

let game;
let photo;

function openPage({ isPhone = false } = {}) {
  document.body.innerHTML = PAGE.match(/<div id="photoFrame"[\s\S]*?<\/dialog>/)[0];
  game = {
    lens: 1,
    mode: 'ship',
    sail: { dist: 34 },
    view: { dist: 0.6 },
    size: { w: 1600, h: 1000 },
    look: { x: 0, y: 0 },
    renderer: { capabilities: { maxTextureSize: 16384 } },
  };
  const darkroom = { develop: vi.fn(async () => new Blob(['photo'], { type: 'image/jpeg' })) };
  photo = new PhotoMode({
    game,
    find,
    isPhone,
    darkroom,
    body: document.body,
    sheet: createPhotoSheet({ find, window, asPng: vi.fn() }),
    words: () => ({ place: 'Ellalon', era: '1.5 billion years' }),
    onOpen: vi.fn(),
  });
  photo.settings.hasCaption = false;
}

beforeEach(() => {
  takePicture.mockReset().mockResolvedValue(new Uint8Array(4));
  openPage();
});

describe('photo mode', () => {
  it('opens clear of the panels, and closes with the lens put back', () => {
    photo.toggle();
    expect(photo.onOpen).toHaveBeenCalled();
    expect(document.body.classList.contains('photo')).toBe(true);

    photo.zoom(2);
    expect(game.lens).toBe(2);

    find('photoClose').click();
    expect(photo.isOpen).toBe(false);
    expect(game.lens).toBe(1);
  });

  it('frames the shape that is picked', () => {
    photo.toggle();
    pick('photoShapes', 'Square');

    expect(find('photoFrame').style.width).toBe('1000px');
    expect(find('photoFrame').style.height).toBe('1000px');
  });

  it('offers no 8K to a phone', () => {
    expect(choices('photoSizes')).toEqual(['HD', '4K', '8K']);

    openPage({ isPhone: true });
    expect(choices('photoSizes')).toEqual(['HD', '4K']);
  });

  it('takes the picture that was set up, and shows it with its size', async () => {
    photo.toggle();
    pick('photoShapes', 'Wide');
    await photo.shoot();

    expect(takePicture).toHaveBeenCalledWith(
      game,
      expect.objectContaining({ width: 3840, height: 2160 }),
    );
    expect(photo.isShowing).toBe(true);
    expect(find('shotFacts').textContent).toContain('3840 × 2160');
  });

  it('takes one picture at a time', async () => {
    photo.toggle();
    await Promise.all([photo.shoot(), photo.shoot()]);

    expect(takePicture).toHaveBeenCalledTimes(1);
  });

  it('says so when a picture fails, and is ready for the next', async () => {
    takePicture.mockRejectedValueOnce(new Error('no memory'));
    photo.toggle();
    await photo.shoot();

    expect(photo.isShowing).toBe(false);
    expect(find('photoNote').textContent).toContain('smaller size');
    expect(find('photoShoot').disabled).toBe(false);
  });
});

describe('zooming out in photo mode', () => {
  it('comes back the same way before the long lens starts', () => {
    photo.toggle();
    photo.zoom(0.5);
    photo.zoom(4);

    expect(game.lens).toBe(2);
    expect(game.sail.dist).toBe(34);
  });

  it('stops at the end of the slider', () => {
    photo.toggle();
    photo.zoom(0.01);

    expect(game.sail.dist).toBe(136);
    expect(find('photoLens').value).toBe('-2');
  });

  it('leaves the eyes of the astronaut to show them from behind', () => {
    game.mode = 'ground';
    photo.toggle();
    photo.zoom(0.5);
    expect(game.view.dist).toBeCloseTo(6.4);

    photo.zoom(2);
    expect(game.view.dist).toBe(0.6);
  });

  it('offers no zoom out where the camera has a path of its own', () => {
    game.mode = 'flight';
    photo.toggle();
    photo.zoom(0.5);

    expect(game.lens).toBe(1);
    expect(find('photoLens').min).toBe('0');
  });
});

describe('a drag in photo mode', () => {
  it('turns the view slower through a long lens, and no faster from far back', () => {
    photo.toggle();
    photo.change({ lens: 4 });
    game.look = { x: 40, y: -20 };
    photo.aim();
    expect(game.look).toEqual({ x: 10, y: -5 });

    photo.change({ lens: 0.5 });
    photo.aim();
    expect(game.look).toEqual({ x: 10, y: -5 });
  });
});
