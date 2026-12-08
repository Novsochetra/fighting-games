// @vitest-environment happy-dom
import { describe, expect, it, vi } from 'vitest';
import { createScanView } from '../../src/scan-view.js';

const WORDS = { title: 'Scan', hint: 'Point at the code', cancel: 'Cancel' };

describe('what a scan shows', () => {
  it('is a dialog of the camera, a frame to aim with, help and a way out', () => {
    const view = createScanView(document, { words: WORDS, onCancel: vi.fn() });
    const { root } = view;

    expect(root.getAttribute('role')).toBe('dialog');
    expect(root.getAttribute('aria-label')).toBe('Scan');
    expect(root.querySelector('.qr-scan-video')).toBe(view.video);
    expect(root.querySelector('.qr-scan-frame')).not.toBeNull();
    expect(root.querySelector('.qr-scan-hint').textContent).toBe('Point at the code');
    expect(root.querySelector('.qr-scan-cancel').textContent).toBe('Cancel');
  });

  it('plays the camera inline and muted, as iPhone asks', () => {
    const { video } = createScanView(document, { words: WORDS, onCancel: vi.fn() });

    expect(video.hasAttribute('playsinline')).toBe(true);
    expect(video.muted).toBe(true);
  });

  it('says what the game tells it to, as text', () => {
    const view = createScanView(document, { words: WORDS, onCancel: vi.fn() });

    view.say('<b>not ours</b>');

    expect(view.root.querySelector('.qr-scan-hint').textContent).toBe('<b>not ours</b>');
  });

  it('cancels from its button', () => {
    const onCancel = vi.fn();
    const view = createScanView(document, { words: WORDS, onCancel });

    view.cancel.click();

    expect(onCancel).toHaveBeenCalledTimes(1);
  });
});
