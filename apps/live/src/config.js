import { findLanAddress, withLanOrigins } from './pads/lan-address.js';

export const DEFAULT_PORT = 8766;

const DEFAULT_ORIGINS =
  'https://morodokangkor.com,https://www.morodokangkor.com,https://khmerarcade.games,https://www.khmerarcade.games';
const DEFAULT_GAMES = 'morodok-angkor';
// off Railway, the arcade's dev server (npm run dev) is a page too
const DEV_ORIGIN = 'http://localhost:8765';
const VOICE_VARIABLES = ['LIVEKIT_URL', 'LIVEKIT_API_KEY', 'LIVEKIT_API_SECRET'];

function listOf(value, fallback) {
  return (value || fallback)
    .split(',')
    .map((item) => item.trim())
    .filter(Boolean);
}

function readPort(value) {
  const port = value === undefined || value === '' ? DEFAULT_PORT : Number(value);
  if (!Number.isInteger(port) || port < 0 || port > 65535) {
    throw new Error(`PORT must be a whole number from 0 to 65535, got "${value}"`);
  }

  return port;
}

// The secret is never printed: only the name of a variable that is missing.
function readVoice(env) {
  const missing = VOICE_VARIABLES.filter((name) => !env[name]?.trim());
  if (missing.length > 0) {
    throw new Error(`Set ${missing.join(', ')} for the voice server (docs/deploy-railway.md)`);
  }

  return {
    url: env.LIVEKIT_URL.trim(),
    apiKey: env.LIVEKIT_API_KEY.trim(),
    apiSecret: env.LIVEKIT_API_SECRET.trim(),
    roomPrefix: env.ROOM_PREFIX ?? '',
  };
}

function originsOf(env, onRailway) {
  const origins = listOf(env.ALLOWED_ORIGINS, DEFAULT_ORIGINS);

  return onRailway || origins.includes(DEV_ORIGIN) ? origins : [...origins, DEV_ORIGIN];
}

// On Railway its edge proxy is the only way in: every interface, and one trusted hop. On a Mac,
// `lanAddress` is its Wi-Fi address, which a phone reaches a pad page on localhost by
export function readLiveConfig(env, { lanAddressOf = findLanAddress } = {}) {
  const onRailway = Boolean(env.RAILWAY_ENVIRONMENT_ID);
  const lanAddress = onRailway ? null : env.LAN_ADDRESS || lanAddressOf();

  return {
    port: readPort(env.PORT),
    host: env.HOST || (onRailway ? '0.0.0.0' : '127.0.0.1'),
    trustProxy: (env.TRUST_PROXY || (onRailway ? '1' : '')) === '1',
    lanAddress,
    origins: withLanOrigins(originsOf(env, onRailway), lanAddress),
    games: listOf(env.LIVE_GAMES, DEFAULT_GAMES),
    voice: readVoice(env),
  };
}
