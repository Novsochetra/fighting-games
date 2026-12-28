import { describe, expect, it } from 'vitest';
import { sharedPageKey } from '../../src/routes/shared-pages.js';

const SECRET = '0123456789abcdef0123456789abcdef';

describe('sharedPageKey', () => {
  it('names the page in the bucket for a secret', () => {
    expect(sharedPageKey(`/shared/${SECRET}`)).toBe(`shared/${SECRET}/index.html`);
    expect(sharedPageKey(`/shared/${SECRET}/`)).toBe(`shared/${SECRET}/index.html`);
  });

  it.each([
    '/',
    '/shared/',
    `/shared/${SECRET.toUpperCase()}`,
    `/shared/${SECRET}0`,
    `/shared/${SECRET}/../../posters`,
    `/shared/%2e%2e/${SECRET}`,
    `/games/shared/${SECRET}`,
  ])('has no page for %s', (pathname) => {
    expect(sharedPageKey(pathname)).toBeNull();
  });
});
