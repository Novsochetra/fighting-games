import { LIGHT_YEARS } from '../sim/scale.js';

export const degrees = (kelvin) => `${Math.round(kelvin - 273.15)} °C`;

export function farWords(distance) {
  const lightYears = distance * LIGHT_YEARS;

  if (lightYears < 1e4) {
    return `${Math.round(lightYears / 10) * 10} light years`;
  }

  return lightYears < 1e6
    ? `${Math.round(lightYears / 1000)} thousand light years`
    : `${(lightYears / 1e6).toFixed(1)} million light years`;
}

export function spanWords(millionYears) {
  const rounded = Math.max(0, Math.round(millionYears));

  if (rounded < 1000) {
    return `${rounded} million years`;
  }

  return rounded < 1e6
    ? `${(rounded / 1000).toFixed(1)} billion years`
    : `${(rounded / 1e6).toFixed(1)} trillion years`;
}
