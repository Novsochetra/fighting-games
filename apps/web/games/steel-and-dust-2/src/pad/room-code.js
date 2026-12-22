const CODE = /^[A-Z2-9]{6}$/;

// a code as a friend reads it out: any case, with spaces or a dash
export const tidyCode = (typed) => typed.toUpperCase().replace(/[\s-]/g, '');

export const isRoomCode = (code) => CODE.test(code);

function linkOf(text) {
  try {
    return new URL(text);
  } catch {
    return null;
  }
}

const pageOf = (pathname) => pathname.replace(/index\.html$/, '');

// a QR code the computer shows is this game's own page with the room's code. Only the code is
// taken, so a QR code from anywhere else, another game's included, sends the phone nowhere
export function codeOfScan(text, gamePath) {
  const link = linkOf(text);
  if (!link || pageOf(link.pathname) !== pageOf(gamePath)) {
    return null;
  }

  const code = tidyCode(link.searchParams.get('code') ?? '');

  return isRoomCode(code) ? code : null;
}
