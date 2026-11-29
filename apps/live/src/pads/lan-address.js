import { networkInterfaces } from 'node:os';

const LOCAL_HOSTS = new Set(['localhost', '127.0.0.1', '[::1]']);
const PRIVATE_IPV4 = /^(10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.)/;

// the Mac's address on its Wi-Fi, which a phone beside it reaches it by
export function findLanAddress(interfaces = networkInterfaces()) {
  const addresses = Object.values(interfaces)
    .flat()
    .filter((entry) => entry?.family === 'IPv4' && !entry.internal)
    .map((entry) => entry.address);

  return addresses.find((address) => PRIVATE_IPV4.test(address)) ?? null;
}

const isLocalOrigin = (origin) => LOCAL_HOSTS.has(new URL(origin).hostname);

// a page opened on the Mac as localhost names localhost, which on a phone is the phone itself: its
// pad link names the Mac by its Wi-Fi address instead
export function originOnLan(origin, lanAddress) {
  if (!lanAddress || !isLocalOrigin(origin)) {
    return origin;
  }

  const url = new URL(origin);
  url.hostname = lanAddress;

  return url.origin;
}

// the pad page a phone opens from that link is on the Mac's Wi-Fi address, so it may open sockets
// as the same page on localhost may
export function withLanOrigins(origins, lanAddress) {
  const onLan = origins.filter(isLocalOrigin).map((origin) => originOnLan(origin, lanAddress));

  return [...new Set([...origins, ...onLan])];
}
