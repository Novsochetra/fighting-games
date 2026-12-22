const DEV_LIVE_PORT = 8766;

// a page served over plain http is the dev server on a computer, whose live service
// (`npm run live`) answers on the same host, so a phone on the Wi-Fi reaches both by its address
export function liveUrlFor(location, productionUrl) {
  return location.protocol === 'http:'
    ? `http://${location.hostname}:${DEV_LIVE_PORT}`
    : productionUrl;
}
